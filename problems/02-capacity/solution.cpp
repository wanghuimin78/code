#include <algorithm>
#include <iostream>
#include <vector>

bool fits(const std::vector<long long>& weights, int k, long long limit) {
    int boxes = 1;
    long long used = 0;
    for (auto w : weights) {
        if (used + w > limit) {
            ++boxes;
            used = 0;
        }
        used += w;
    }
    return boxes <= k;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, k;
    if (!(std::cin >> n >> k)) return 0;
    std::vector<long long> weights(n);
    long long lo = 0, hi = 0;
    for (auto& w : weights) {
        std::cin >> w;
        lo = std::max(lo, w);
        hi += w;
    }
    while (lo < hi) {
        const auto mid = lo + (hi - lo) / 2;
        if (fits(weights, k, mid)) hi = mid;
        else lo = mid + 1;
    }
    std::cout << lo << '\n';
}
