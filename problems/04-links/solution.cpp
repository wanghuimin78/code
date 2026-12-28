#include <algorithm>
#include <iostream>
#include <numeric>
#include <vector>

class DSU {
    std::vector<int> parent, size;

public:
    explicit DSU(int n) : parent(n + 1), size(n + 1, 1) {
        std::iota(parent.begin(), parent.end(), 0);
    }

    int find(int x) {
        if (parent[x] != x) parent[x] = find(parent[x]);
        return parent[x];
    }

    bool join(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return false;
        if (size[a] < size[b]) std::swap(a, b);
        parent[b] = a;
        size[a] += size[b];
        return true;
    }
};

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, m;
    if (!(std::cin >> n >> m)) return 0;
    DSU dsu(n);
    int components = n;
    while (m--) {
        int u, v;
        std::cin >> u >> v;
        if (dsu.join(u, v)) --components;
        std::cout << components << '\n';
    }
}
