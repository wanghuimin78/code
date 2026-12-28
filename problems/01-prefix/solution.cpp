#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, q;
    if (!(std::cin >> n >> q)) return 0;
    std::vector<long long> prefix(n + 1);
    for (int i = 1; i <= n; ++i) {
        long long delta;
        std::cin >> delta;
        prefix[i] = prefix[i - 1] + delta;
    }
    while (q--) {
        int l, r;
        std::cin >> l >> r;
        std::cout << prefix[r] - prefix[l - 1] << '\n';
    }
}
