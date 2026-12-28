#include <iostream>
#include <queue>
#include <string>
#include <utility>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, m;
    if (!(std::cin >> n >> m)) return 0;
    std::vector<std::string> grid(n);
    std::vector<std::vector<int>> dist(n, std::vector<int>(m, -1));
    std::queue<std::pair<int, int>> q;
    for (int r = 0; r < n; ++r) {
        std::cin >> grid[r];
        for (int c = 0; c < m; ++c) {
            if (grid[r][c] == 'S') {
                dist[r][c] = 0;
                q.emplace(r, c);
            }
        }
    }
    constexpr int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
    while (!q.empty()) {
        auto [r, c] = q.front();
        q.pop();
        if (grid[r][c] == 'T') {
            std::cout << dist[r][c] << '\n';
            return 0;
        }
        for (int i = 0; i < 4; ++i) {
            int x = r + dr[i], y = c + dc[i];
            if (x < 0 || x >= n || y < 0 || y >= m) continue;
            if (grid[x][y] == '#' || dist[x][y] != -1) continue;
            dist[x][y] = dist[r][c] + 1;
            q.emplace(x, y);
        }
    }
    std::cout << -1 << '\n';
}
