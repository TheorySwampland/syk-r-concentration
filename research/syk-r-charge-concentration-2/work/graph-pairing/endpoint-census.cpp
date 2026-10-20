#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <string>
#include <vector>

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
    long long total_e=0,total_d=0,forbidden=0;
    std::map<long long,int> hist;
    for(const auto& [key, vals]: census) {
        auto [r,y,z,x,a]=vals;
        long long e=std::max(0ll,x-z+y-a);
        long long d=std::max(0ll,z-x);
        total_e+=e; total_d+=d; forbidden+=std::max(0ll,z+y-x-a);
        if(e) ++hist[e];
    }
    std::cout<<"e="<<total_e<<" d="<<total_d<<" forbidden="<<forbidden<<"\n";
    for(const auto [k,v]:hist) std::cout<<k<<":"<<v<<"\n";
}
