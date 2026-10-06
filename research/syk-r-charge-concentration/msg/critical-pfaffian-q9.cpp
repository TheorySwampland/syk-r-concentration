// Exact color-exhaustion Pfaffian witness search. The output is independently replayable.
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <numeric>
#include <queue>
#include <random>
#include <stdexcept>
#include <string>
#include <tuple>
#include <vector>
#include <boost/graph/adjacency_list.hpp>
#include <boost/graph/max_cardinality_matching.hpp>

using U = uint32_t;
constexpr U absent = std::numeric_limits<U>::max();
struct Edge { U a,b,color,group; };

int main(int argc, char** argv) {
    if(argc!=6) { std::cerr<<"usage: search q seed tail_cutoff seconds output.json\n"; return 2; }
    int q=std::stoi(argv[1]),n=3*q;
    uint64_t seed=std::stoull(argv[2]);
    U cutoff=std::stoul(argv[3]);
    double seconds=std::stod(argv[4]);
    if(q<3||n>30||q%2==0) throw std::runtime_error("unsupported q");
    auto start=std::chrono::steady_clock::now();
    auto elapsed=[&](){return std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();};
    U full=(U(1)<<n)-1;
    std::vector<U> active,position(U(1)<<n,absent),colors,counts,pattern;
    for(U mask=(U(1)<<q)-1;mask<=full;) {
        position[mask]=active.size(); active.push_back(mask);
        U low=mask&-mask,next=mask+low;
        mask=next+(((next^mask)/low)>>2);
    }
    U initial=active.size();
    for(U mask=(U(1)<<q)-1;mask<(U(1)<<(2*q-1));) {
        pattern.push_back(mask);
        U low=mask&-mask,next=mask+low;
        mask=next+(((next^mask)/low)>>2);
    }
    auto present=[&](U mask){return position[mask]!=absent;};
    auto erase=[&](U mask){
        U p=position[mask];
        if(p==absent) throw std::runtime_error("double erase");
        U last=active.back(); active[p]=last; position[last]=p;
        active.pop_back(); position[mask]=absent;
    };
    auto exhaust=[&](U color){
        U count=0;
        if(active.size()<2*pattern.size()) {
            for(U i=0;i<active.size();) {
                U a=active[i],b=full^color^a;
                if(!(a&color)&&present(b)) { erase(a);erase(b);++count; }
                else ++i;
            }
        } else {
            std::vector<U> bit,lo(U(1)<<q),hi(U(1)<<q);
            for(int i=0;i<n;++i) if(!(color&(U(1)<<i))) bit.push_back(U(1)<<i);
            if(bit.size()!=U(2*q)) throw std::runtime_error("bad color");
            for(U i=1;i<(U(1)<<q);++i) {
                U j=i&(i-1),k=__builtin_ctz(i);
                lo[i]=lo[j]|bit[k];hi[i]=hi[j]|bit[q+k];
            }
            for(U p:pattern) {
                U a=lo[p&((U(1)<<q)-1)]|hi[p>>q],b=full^color^a;
                if(present(a)&&present(b)) {erase(a);erase(b);++count;}
            }
        }
        if(!count) throw std::runtime_error("zero color");
        colors.push_back(color);counts.push_back(count);
        return count;
    };
    std::mt19937_64 rng(seed);
    double lastlog=0;
    while(active.size()>cutoff&&elapsed()<seconds) {
        U a,b;
        do {a=active[rng()%active.size()];b=active[rng()%active.size()];} while(a&b);
        exhaust(full^a^b);
        if(elapsed()-lastlog>10) {
            std::cerr<<"prefix seconds="<<elapsed()<<" colors="<<colors.size()<<" residual="<<active.size()<<" last_count="<<counts.back()<<std::endl;
            lastlog=elapsed();
        }
    }
    std::string status="budget_exhausted";
    U prefixcolors=colors.size(),tailvertices=active.size(),tailisolated=0,tailmatched=0;
    std::vector<std::tuple<U,U,U>> tailedges;
    if(active.size()<=cutoff) {
        std::cerr<<"tail start seconds="<<elapsed()<<" colors="<<colors.size()<<" residual="<<active.size()<<std::endl;
        std::vector<U> vertex=active;
        std::vector<Edge> edges;
        for(U a=0;a<vertex.size();++a) for(U b=a+1;b<vertex.size();++b)
            if(!(vertex[a]&vertex[b])) edges.push_back({a,b,full^vertex[a]^vertex[b],0});
        std::sort(edges.begin(),edges.end(),[](const Edge&a,const Edge&b){return a.color<b.color;});
        std::vector<U> begin,groupcount,groupcolor;
        std::vector<std::vector<U>> incidence(vertex.size());
        for(U i=0;i<edges.size();++i) {
            if(i==0||edges[i].color!=edges[i-1].color) {
                begin.push_back(i);groupcount.push_back(0);groupcolor.push_back(edges[i].color);
            }
            edges[i].group=groupcount.size()-1;++groupcount.back();
            incidence[edges[i].a].push_back(i);incidence[edges[i].b].push_back(i);
        }
        begin.push_back(edges.size());
        std::vector<unsigned char> alive(vertex.size(),1),edgealive(edges.size(),1);
        std::priority_queue<std::pair<U,U>> heap;
        for(U g=0;g<groupcount.size();++g) if(groupcount[g]>1) heap.push({groupcount[g],g});
        auto killvertex=[&](U v){
            if(!alive[v]) throw std::runtime_error("tail double erase");
            alive[v]=0;erase(vertex[v]);
            for(U e:incidence[v]) if(edgealive[e]) {
                edgealive[e]=0;U g=edges[e].group;--groupcount[g];
                if(groupcount[g]>1) heap.push({groupcount[g],g});
            }
        };
        while(!heap.empty()) {
            auto [count,g]=heap.top();heap.pop();
            if(count!=groupcount[g]) continue;
            U removed=0;
            for(U i=begin[g];i<begin[g+1];++i) if(edgealive[i]) {
                killvertex(edges[i].a);killvertex(edges[i].b);++removed;
            }
            if(removed!=count) throw std::runtime_error("tail count mismatch");
            colors.push_back(groupcolor[g]);counts.push_back(removed);
        }
        using G=boost::adjacency_list<boost::vecS,boost::vecS,boost::undirectedS>;
        std::vector<U> compact(vertex.size(),absent),inverse;
        for(U i=0;i<vertex.size();++i) if(alive[i]) {compact[i]=inverse.size();inverse.push_back(i);}
        G graph(inverse.size());
        U singletonedges=0;
        for(U i=0;i<edges.size();++i) if(edgealive[i]) {
            if(groupcount[edges[i].group]!=1) throw std::runtime_error("nonunique tail color");
            boost::add_edge(compact[edges[i].a],compact[edges[i].b],graph);++singletonedges;
        }
        for(U i=0;i<inverse.size();++i) if(boost::degree(i,graph)==0) ++tailisolated;
        std::cerr<<"blossom seconds="<<elapsed()<<" vertices="<<inverse.size()<<" edges="<<singletonedges<<" isolates="<<tailisolated<<std::endl;
        std::vector<G::vertex_descriptor> mate(inverse.size());
        auto mmap=boost::make_iterator_property_map(mate.begin(),get(boost::vertex_index,graph));
        if(!boost::checked_edmonds_maximum_cardinality_matching(graph,mmap)) throw std::runtime_error("matching verification failed");
        for(U i=0;i<inverse.size();++i) if(mate[i]!=G::null_vertex()&&i<mate[i]) {
            U a=vertex[inverse[i]],b=vertex[inverse[mate[i]]],color=full^a^b;
            erase(a);erase(b);colors.push_back(color);counts.push_back(1);++tailmatched;
            tailedges.push_back({a,b,color});
        }
        status="complete";
    }
    if(std::accumulate(counts.begin(),counts.end(),uint64_t(0))*2+active.size()!=initial) throw std::runtime_error("vertex accounting failed");
    auto sortedcolors=colors;std::sort(sortedcolors.begin(),sortedcolors.end());
    if(std::adjacent_find(sortedcolors.begin(),sortedcolors.end())!=sortedcolors.end()) throw std::runtime_error("duplicate color");
    std::sort(active.begin(),active.end());
    std::ofstream out(argv[5]);
    if(!out) throw std::runtime_error("cannot open output");
    out<<"{\"q\":"<<q<<",\"seed\":"<<seed<<",\"status\":\""<<status<<"\",\"elapsed_seconds\":"<<elapsed()<<",\"prefix_color_count\":"<<prefixcolors<<",\"tail_start_vertex_count\":"<<tailvertices<<",\"singleton_tail_isolated_count\":"<<tailisolated<<",\"tail_matching_count\":"<<tailmatched;
    auto array=[&](const char* key,const std::vector<U>& value){out<<",\""<<key<<"\":[";for(U i=0;i<value.size();++i){if(i)out<<",";out<<value[i];}out<<"]";};
    array("colors",colors);array("counts",counts);array("remaining",active);
    out<<",\"tail_matching_edge\":[";
    for(U i=0;i<tailedges.size();++i) {if(i)out<<",";auto [a,b,c]=tailedges[i];out<<"["<<a<<","<<b<<","<<c<<"]";}
    out<<"],\"coordinate_convention\":\"bit i denotes coordinate i+1\",\"tail_repair\":\"verified maximum-cardinality matching after every residual color is unique\"}\n";
    std::cerr<<"done seconds="<<elapsed()<<" status="<<status<<" colors="<<colors.size()<<" residual="<<active.size()<<std::endl;
}
