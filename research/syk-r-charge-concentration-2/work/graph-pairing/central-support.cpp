#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <string>
#include <vector>
#include <functional>
#include <chrono>

// Exact exterior-character count for full root tori on 32 arc coordinates.
// Adapted from pinned upstream q11-full-two-star-character-deficit.cpp.
// No multiplication rank is inferred from a missing dimension deficit.
using Count = std::uint64_t;
constexpr int degree_max = 12;
int root_rank = 6;
std::array<int, 6> bound{4, 4, 4, 4, 4, 6};
int states = 1;

int encode(const std::array<int, 6>& weight) {
    int index = 0;
    for (int i = 0; i < root_rank; ++i) {
        index = index * (2 * bound[i] + 1) + weight[i] + bound[i];
    }
    return index;
}

std::array<int, 6> decode(int index) {
    std::array<int, 6> weight{};
    for (int i = root_rank - 1; i >= 0; --i) {
        weight[i] = index % (2 * bound[i] + 1) - bound[i];
        index /= 2 * bound[i] + 1;
    }
    return weight;
}

int main(int argc, char** argv) {
    const bool parallel_edge = argc > 1 && std::string(argv[1]) == "parallel";
    std::vector<std::pair<int, int>> edges;
    if (parallel_edge) {
        root_rank = 5;
        bound = {6, 6, 5, 5, 5, 0};
        for (int i = 0; i < 6; ++i) {
            for (int j = i + 1; j < 6; ++j) edges.push_back({i, j});
        }
        edges.push_back({0, 1});
    } else {
        for (int i = 0; i < 5; ++i) edges.push_back({i, (i + 1) % 5});
        for (int i = 0; i < 5; ++i) {
            edges.push_back({5, i});
            edges.push_back({6, i});
        }
        edges.push_back({5, 6});
    }
    for (int i = 0; i < root_rank; ++i) states *= 2 * bound[i] + 1;

    std::vector<std::array<int, 6>> shifts;
    for (auto [a, b] : edges) for (int sign : {1, -1}) {
        std::array<int, 7> weight{};
        weight[a] = sign;
        weight[b] = -sign;
        std::array<int, 6> root{};
        std::copy_n(weight.begin(), root_rank, root.begin());
        shifts.push_back(root);
    }

    std::vector<Count> dp((degree_max + 1) * states);
    std::vector<std::array<int, 6>> coordinate(states);
    for (int index = 0; index < states; ++index) coordinate[index] = decode(index);
    const int zero = encode({0, 0, 0, 0, 0, 0});
    dp[zero] = 1;
    int processed = 0;
    for (const auto& shift : shifts) {
        std::vector<int> destination(states, -1);
        for (int index = 0; index < states; ++index) {
            auto weight = coordinate[index];
            bool valid = true;
            for (int i = 0; i < root_rank; ++i) {
                weight[i] += shift[i];
                valid &= std::abs(weight[i]) <= bound[i];
            }
            if (valid) destination[index] = encode(weight);
        }
        for (int degree = std::min(degree_max, processed + 1); degree >= 1; --degree) {
            Count* target = dp.data() + degree * states;
            const Count* source = dp.data() + (degree - 1) * states;
            for (int index = 0; index < states; ++index) if (source[index]) {
                if (destination[index] < 0) {
                    std::cerr << "Nonzero state escaped the vertex degree bound.\n";
                    return 2;
                }
                target[destination[index]] += source[index];
            }
        }
        ++processed;
    }


    const bool quotient = argc > 1 && std::string(argv[1]) == "quotient";
    std::map<std::array<int, 6>, std::array<long long, 5>> census;
    for (int index = 0; index < states; ++index) {
        auto key=coordinate[index];
        if (quotient) {
            int a=key[0],u=key[5];
            for(int i=0;i<4;++i) key[i]=key[i+1]-a;
            key[4]=((u-a)%7+7)%7; key[5]=0;
        }
        for(int j=0;j<5;++j) census[key][j]+=dp[(8+j)*states+index];
    }

    int cutoff=argc>2?std::atoi(argv[2]):256; int minimum=argc>3?std::atoi(argv[3]):0;
    std::map<std::array<int,6>,int> ids;
    std::vector<int> lookup(states,-1), size;
    std::vector<std::array<int,6>> keys;
    for(auto& [key,v]:census) if(v[1]+v[2]+v[3]+v[4]>minimum&&v[1]+v[2]+v[3]+v[4]<=cutoff) {
        ids[key]=size.size();size.push_back(v[1]+v[2]+v[3]+v[4]);keys.push_back(key);
    }
    for(int i=0;i<states;++i){
        auto key=coordinate[i];
        if(quotient){int a=key[0],u=key[5];for(int j=0;j<4;++j)key[j]=key[j+1]-a;key[4]=((u-a)%7+7)%7;key[5]=0;}
        auto it=ids.find(key);if(it!=ids.end())lookup[i]=it->second;
    }
    std::vector<std::vector<uint64_t>> monomial(size.size());
    for(int i=0;i<(int)size.size();++i) monomial[i].reserve(size[i]);
    std::array<int,6> w{};
    long long enumerated=0;
    auto enumerate=[&](auto&& self,int at,int left,uint64_t mask)->void{
        if(left==0){++enumerated;int id=lookup[encode(w)];if(id>=0)monomial[id].push_back(mask);return;}
        for(int i=at;i<=32-left;++i){
            for(int j=0;j<root_rank;++j)w[j]+=shifts[i][j];
            self(self,i+1,left-1,mask|(1ull<<i));
            for(int j=0;j<root_rank;++j)w[j]-=shifts[i][j];
        }
    };
    enumerate(enumerate,0,12,0);enumerate(enumerate,0,11,1ull<<32);enumerate(enumerate,0,10,(1ull<<33)|(1ull<<34));enumerate(enumerate,0,9,(1ull<<32)|(1ull<<33)|(1ull<<34));
    std::cerr<<"Enumerated "<<enumerated<<" monomials; retained "<<size.size()<<" blocks.\n";
    auto reverse=[](uint64_t a){return ((a&0x55555555ull)<<1)|((a&0xaaaaaaaaull)>>1)|(a&0x700000000ull);};
    long long deficit=0,baseline=0,extras=0,kept_monomials=0;
    std::map<int,int> extrahist;
    for(int block=0;block<(int)size.size();++block){
        const auto& v=monomial[block];int n=v.size();
        if(n!=size[block]){std::cerr<<"size mismatch "<<n<<" "<<size[block]<<"\n";return 4;}
        kept_monomials+=n;
        std::vector<std::vector<int>> adj(n);
        for(int i=0;i<n;++i)for(int j=0;j<n;++j)if(!(v[i]&reverse(v[j])))adj[i].push_back(j);
        std::vector<int> match(n,-1),seen(n);int stamp=0,rank=0;
        auto augment=[&](auto&& self,int u)->bool{
            for(int j:adj[u])if(seen[j]!=stamp){seen[j]=stamp;if(match[j]<0||self(self,match[j])){match[j]=u;return true;}}
            return false;
        };
        for(int i=0;i<n;++i){++stamp;if(augment(augment,i))++rank;}
        auto vv=census[keys[block]];
        int base=std::max(0ll,std::abs(vv[3]-vv[2])+vv[1]-vv[4]);
        deficit+=n-rank;baseline+=base;
        if(n-rank>base){
            int extra=n-rank-base;extras+=extra;++extrahist[extra];
            std::cout<<"extra "<<extra<<" dim "<<n<<" rank "<<rank<<" A "<<vv[4]<<" X "<<vv[3]<<" Z "<<vv[2]<<" Y "<<vv[1]<<" key ";for(auto a:keys[block])std::cout<<a<<",";std::cout<<"\n";
        }
    }
    std::cout<<"{\"cutoff\":"<<cutoff<<",\"blocks\":"<<size.size()<<",\"monomials\":"<<kept_monomials<<",\"support_deficit\":"<<deficit<<",\"dimension_deficit\":"<<baseline<<",\"extra_deficit\":"<<extras<<"}\n";
}
