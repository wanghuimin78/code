#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, capacity;
    if (!(std::cin >> n >> capacity)) return 0;
    std::vector<long long> dp(capacity + 1);
    while (n--) {
        int weight;
        long long value;
        std::cin >> weight >> value;
        // Descending order keeps dp[c - weight] on the previous row.
        for (int c = capacity; c >= weight; --c)
            dp[c] = std::max(dp[c], dp[c - weight] + value);
    }
    std::cout << dp[capacity] << '\n';
}
