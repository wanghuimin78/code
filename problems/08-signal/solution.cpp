#include <iostream>
#include <string>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    std::string text, pattern;
    if (!(std::cin >> text >> pattern)) return 0;
    const int m = static_cast<int>(pattern.size());
    std::vector<int> pi(m);
    for (int i = 1, j = 0; i < m; ++i) {
        while (j > 0 && pattern[i] != pattern[j]) j = pi[j - 1];
        if (pattern[i] == pattern[j]) ++j;
        pi[i] = j;
    }
    int count = 0, j = 0;
    for (char ch : text) {
        while (j > 0 && ch != pattern[j]) j = pi[j - 1];
        if (ch == pattern[j]) ++j;
        if (j == m) {
            ++count;
            j = pi[j - 1];
        }
    }
    std::cout << count << '\n';
}
