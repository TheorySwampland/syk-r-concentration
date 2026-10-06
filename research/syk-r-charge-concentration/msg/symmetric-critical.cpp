// Symmetric exterior-matrix determinant certificates by color exhaustion.
// Generalizes critical-pfaffian-q9.cpp; never forms a dense matrix.
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <functional>
#include <iostream>
#include <limits>
#include <numeric>
#include <queue>
#include <random>
#include <stdexcept>
#include <string>
#include <tuple>
#include <vector>

using U=uint32_t;
constexpr U absent=std::numeric_limits<U>::max();
struct Edge {U a,b,color,group;};

int main(int argc,char**argv) {
    if(argc!=7&&argc!=8) {std::cerr<<"usage: search q p seed cutoff seconds output.json [disjoint_prefix|randomtie|disjoint_randomtie]\n";return 2;}
    int q=std::stoi(argv[1]),p=std::stoi(argv[2]),n=q+2*p;
    uint64_t seed=std::stoull(argv[3]);
    U cutoff=std::stoul(argv[4]); double seconds=std::stod(argv[5]);
    if(q<3||q%2!=1||p<2||p%2!=0||n>30) throw std::runtime_error("unsupported parameter");
    auto start=std::chrono::steady_clock::now();
    auto elapsed=[&](){return std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();};
    U full=(U(1)<<n)-1;
    std::vector<U> active,position(U(1)<<n,absent),colors,counts,pattern;
    for(U mask=(U(1)<<p)-1;mask<=full;) {
        position[mask]=active.size();active.push_back(mask);
        U low=mask&-mask,next=mask+low;mask=next+(((next^mask)/low)>>2);
    }
    U initial=active.size();
    for(U mask=(U(1)<<p)-1;mask<(U(1)<<(2*p-1));) {
        pattern.push_back(mask);
        U low=mask&-mask,next=mask+low;mask=next+(((next^mask)/low)>>2);
    }
    auto present=[&](U mask){return position[mask]!=absent;};
    auto erase=[&](U mask){
        U k=position[mask];if(k==absent)throw std::runtime_error("double erase");
        U last=active.back();active[k]=last;position[last]=k;active.pop_back();position[mask]=absent;
    };
    auto exhaust=[&](U color){
        U count=0;
        if(active.size()<2*pattern.size()) {
            for(U i=0;i<active.size();) {
                U a=active[i],b=full^color^a;
                if(!(a&color)&&present(b)){erase(a);erase(b);++count;}else ++i;
            }
        }else{
            std::vector<U> bit,lo(U(1)<<p),hi(U(1)<<p);
            for(int i=0;i<n;++i)if(!(color&(U(1)<<i)))bit.push_back(U(1)<<i);
            if(bit.size()!=U(2*p))throw std::runtime_error("bad color");
            for(U i=1;i<(U(1)<<p);++i){U j=i&(i-1),k=__builtin_ctz(i);lo[i]=lo[j]|bit[k];hi[i]=hi[j]|bit[p+k];}
            for(U pat:pattern){U a=lo[pat&((U(1)<<p)-1)]|hi[pat>>p],b=full^color^a;if(present(a)&&present(b)){erase(a);erase(b);++count;}}
        }
        if(!count)throw std::runtime_error("zero color");
        colors.push_back(color);counts.push_back(count);
    };
    std::string mode=argc==8?argv[7]:"random";
    bool disjoint_prefix=mode.find("disjoint")!=std::string::npos;
    bool randomtie=mode.find("randomtie")!=std::string::npos;
    bool mindegree=mode.find("mindegree")!=std::string::npos;
    if(disjoint_prefix){if(p!=q+1)throw std::runtime_error("disjoint prefix requires p=q+1");exhaust((U(1)<<q)-1);exhaust(((U(1)<<q)-1)<<q);}
    std::mt19937_64 rng(seed);double lastlog=0;bool sample_stall=false;
    while(active.size()>cutoff&&elapsed()<seconds){
        U a=0,b=0,attempt=0;
        do{a=active[rng()%active.size()];b=active[rng()%active.size()];++attempt;}while((a&b)&&attempt<1000000);
        if(a&b){sample_stall=true;break;}
        exhaust(full^a^b);
        if(elapsed()-lastlog>10){std::cerr<<"prefix seconds="<<elapsed()<<" colors="<<colors.size()<<" residual="<<active.size()<<std::endl;lastlog=elapsed();}
    }
    std::string status="budget_exhausted";
    U sampledcolors=colors.size(),tailvertices=active.size(),isolated=0,matching_size=0,singletonedges=0,singletonvertices=0;
    std::vector<std::vector<U>> tailcomponent;
    if(active.size()<=cutoff||(sample_stall&&active.size()<=30000)) {
        std::vector<U> vertex=active;std::vector<Edge> edges;
        for(U a=0;a<vertex.size();++a)for(U b=a+1;b<vertex.size();++b)
            if(!(vertex[a]&vertex[b]))edges.push_back({a,b,full^vertex[a]^vertex[b],0});
        std::sort(edges.begin(),edges.end(),[](const Edge&a,const Edge&b){return a.color<b.color;});
        std::vector<U> begin,groupcount,groupcolor;std::vector<std::vector<U>> incidence(vertex.size());
        for(U i=0;i<edges.size();++i){
            if(i==0||edges[i].color!=edges[i-1].color){begin.push_back(i);groupcount.push_back(0);groupcolor.push_back(edges[i].color);}
            edges[i].group=groupcount.size()-1;++groupcount.back();incidence[edges[i].a].push_back(i);incidence[edges[i].b].push_back(i);
        }
        begin.push_back(edges.size());
        std::vector<unsigned char> alive(vertex.size(),1),edgealive(edges.size(),1);
        std::priority_queue<std::tuple<U,uint64_t,U>> heap;
        std::priority_queue<std::pair<U,U>,std::vector<std::pair<U,U>>,std::greater<std::pair<U,U>>> vertexheap;
        std::vector<U> degree(vertex.size());
        for(U v=0;v<vertex.size();++v){degree[v]=incidence[v].size();if(degree[v])vertexheap.push({degree[v],v});}
        std::vector<uint64_t> priority(groupcount.size());
        for(U g=0;g<groupcount.size();++g){priority[g]=randomtie?rng():g;if(groupcount[g]>1)heap.push({groupcount[g],priority[g],g});}
        auto killvertex=[&](U v){
            if(!alive[v])throw std::runtime_error("tail double erase");alive[v]=0;erase(vertex[v]);
            for(U e:incidence[v])if(edgealive[e]){edgealive[e]=0;U g=edges[e].group;--groupcount[g];if(groupcount[g]>1)heap.push({groupcount[g],priority[g],g});U other=edges[e].a==v?edges[e].b:edges[e].a;if(alive[other]){--degree[other];if(degree[other])vertexheap.push({degree[other],other});}}
        };
        while(mindegree?!vertexheap.empty():!heap.empty()){
            U count=0,g=absent;
            if(mindegree){
                auto[d,v]=vertexheap.top();vertexheap.pop();if(!alive[v]||d!=degree[v])continue;
                for(U e:incidence[v])if(edgealive[e]){U candidate=edges[e].group;if(groupcount[candidate]>1&&(g==absent||std::make_pair(groupcount[candidate],priority[candidate])>std::make_pair(count,priority[g]))){g=candidate;count=groupcount[g];}}
                if(g==absent)continue;
            }else{
                auto[current,priority_value,group]=heap.top();heap.pop();g=group;count=current;if(count!=groupcount[g])continue;
            }
            U removed=0;for(U i=begin[g];i<begin[g+1];++i)if(edgealive[i]){killvertex(edges[i].a);killvertex(edges[i].b);++removed;}
            if(removed!=count)throw std::runtime_error("tail count mismatch");colors.push_back(groupcolor[g]);counts.push_back(removed);
        }
        std::vector<U> compact(vertex.size(),absent),inverse;
        for(U i=0;i<vertex.size();++i)if(alive[i]){compact[i]=inverse.size();inverse.push_back(i);}
        U nv=inverse.size();singletonvertices=nv;
        std::vector<std::vector<U>> adjacency(nv);
        for(U i=0;i<edges.size();++i)if(edgealive[i]){
            if(groupcount[edges[i].group]!=1)throw std::runtime_error("nonunique tail color");
            U a=compact[edges[i].a],b=compact[edges[i].b];adjacency[a].push_back(b);adjacency[b].push_back(a);++singletonedges;
        }
        for(U i=0;i<nv;++i)if(adjacency[i].empty())++isolated;
        // Hopcroft--Karp on the bipartite double cover of the residual graph.
        std::vector<U> left(nv,absent),right(nv,absent),dist(nv);
        auto bfs=[&](){
            std::queue<U> queue;bool found=false;
            for(U i=0;i<nv;++i){dist[i]=absent;if(left[i]==absent){dist[i]=0;queue.push(i);}}
            while(!queue.empty()){U a=queue.front();queue.pop();for(U b:adjacency[a]){U next=right[b];if(next==absent)found=true;else if(dist[next]==absent){dist[next]=dist[a]+1;queue.push(next);}}}
            return found;
        };
        std::function<bool(U)> dfs=[&](U a){for(U b:adjacency[a]){U next=right[b];if(next==absent||(dist[next]==dist[a]+1&&dfs(next))){left[a]=b;right[b]=a;return true;}}dist[a]=absent;return false;};
        while(bfs())for(U i=0;i<nv;++i)if(left[i]==absent&&dfs(i))++matching_size;
        // Matching arcs have at most one incoming and outgoing arc at each vertex.
        // Their unoriented components are paths, doubled edges, and cycles.
        std::vector<std::vector<U>> selected(nv);
        for(U i=0;i<nv;++i){if(left[i]!=absent)selected[i].push_back(left[i]);if(right[i]!=absent&&right[i]!=left[i])selected[i].push_back(right[i]);}
        std::vector<unsigned char> seen(nv,0);U covered=0;
        auto emit=[&](const std::vector<U>& comp){std::vector<U> masks;for(U i:comp){U mask=vertex[inverse[i]];masks.push_back(mask);erase(mask);++covered;}tailcomponent.push_back(masks);};
        auto walk=[&](U first){
            std::vector<U> path;U prev=absent,cur=first;
            while(!seen[cur]){seen[cur]=1;path.push_back(cur);U next=absent;for(U j:selected[cur])if(j!=prev){next=j;break;}if(next==absent)break;prev=cur;cur=next;}
            return path;
        };
        for(U i=0;i<nv;++i)if(!seen[i]&&selected[i].size()==1){auto path=walk(i);for(U k=0;k+1<path.size();k+=2)emit({path[k],path[k+1]});}
        for(U i=0;i<nv;++i)if(!seen[i]&&!selected[i].empty()){
            auto cycle=walk(i);if(cycle.size()%2)emit(cycle);else for(U k=0;k<cycle.size();k+=2)emit({cycle[k],cycle[k+1]});
        }
        if(covered!=matching_size)throw std::runtime_error("double-cover extraction mismatch");
        status="complete";
    }
    uint64_t tailcovered=0,oddcycles=0;for(const auto& c:tailcomponent){tailcovered+=c.size();if(c.size()%2)++oddcycles;}
    if(std::accumulate(counts.begin(),counts.end(),uint64_t(0))*2+tailcovered+active.size()!=initial)throw std::runtime_error("vertex accounting failed");
    auto sortedcolors=colors;std::sort(sortedcolors.begin(),sortedcolors.end());
    if(std::adjacent_find(sortedcolors.begin(),sortedcolors.end())!=sortedcolors.end())throw std::runtime_error("duplicate color");
    std::sort(active.begin(),active.end());std::ofstream out(argv[6]);if(!out)throw std::runtime_error("cannot open output");
    out<<"{\"q\":"<<q<<",\"p\":"<<p<<",\"n\":"<<n<<",\"seed\":"<<seed<<",\"mode\":\""<<mode<<"\",\"disjoint_prefix\":"<<(disjoint_prefix?"true":"false")<<",\"status\":\""<<status<<"\",\"elapsed_seconds\":"<<elapsed()<<",\"initial_vertex_count\":"<<initial<<",\"sampled_color_count\":"<<sampledcolors<<",\"tail_start_vertex_count\":"<<tailvertices<<",\"singleton_vertex_count\":"<<singletonvertices<<",\"singleton_edge_count\":"<<singletonedges<<",\"singleton_isolated_count\":"<<isolated<<",\"double_cover_matching_size\":"<<matching_size<<",\"odd_cycle_count\":"<<oddcycles;
    auto array=[&](const char*key,const std::vector<U>& value){out<<",\""<<key<<"\":[";for(U i=0;i<value.size();++i){if(i)out<<",";out<<value[i];}out<<"]";};
    array("colors",colors);array("counts",counts);array("remaining",active);
    out<<",\"tail_component\":[";for(U i=0;i<tailcomponent.size();++i){if(i)out<<",";out<<"[";for(U j=0;j<tailcomponent[i].size();++j){if(j)out<<",";out<<tailcomponent[i][j];}out<<"]";}
    out<<"],\"coordinate_convention\":\"bit i denotes coordinate i+1\"}\n";
    std::cerr<<"done q="<<q<<" p="<<p<<" seed="<<seed<<" seconds="<<elapsed()<<" status="<<status<<" prefix_colors="<<colors.size()<<" residual="<<active.size()<<" tail_odd_cycles="<<oddcycles<<" tail_isolates="<<isolated<<std::endl;
}
