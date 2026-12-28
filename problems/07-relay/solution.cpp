#include <functional>
#include <iostream>
#include <limits>
#include <queue>
#include <utility>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, m, s;
    if (!(std::cin >> n >> m >> s)) return 0;
    std::vector<std::vector<std::pair<int, int>>> graph(n + 1);
    while (m--) {
        int u, v, w;
        std::cin >> u >> v >> w;
        graph[u].emplace_back(v, w);
    }
    using State = std::pair<long long, int>;
    std::priority_queue<State, std::vector<State>, std::greater<State>> heap;
    constexpr long long inf = std::numeric_limits<long long>::max();
    std::vector<long long> dist(n + 1, inf);
    dist[s] = 0;
    heap.emplace(0, s);
    while (!heap.empty()) {
        auto [d, u] = heap.top();
        heap.pop();
        if (d != dist[u]) continue;
        for (auto [v, w] : graph[u]) {
            if (d + w < dist[v]) {
                dist[v] = d + w;
                heap.emplace(dist[v], v);
            }
        }
    }
    for (int i = 1; i <= n; ++i) {
        if (i > 1) std::cout << ' ';
        std::cout << (dist[i] == inf ? -1 : dist[i]);
    }
    std::cout << '\n';
}
