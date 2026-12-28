#include <iostream>
#include <vector>

class Fenwick {
    std::vector<long long> tree;

public:
    explicit Fenwick(int n) : tree(n + 1) {}

    void add(int i, long long delta) {
        for (; i < static_cast<int>(tree.size()); i += i & -i)
            tree[i] += delta;
    }

    long long prefix(int i) const {
        long long sum = 0;
        for (; i > 0; i -= i & -i) sum += tree[i];
        return sum;
    }
};

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, q;
    if (!(std::cin >> n >> q)) return 0;
    Fenwick bit(n);
    for (int i = 1; i <= n; ++i) {
        long long delta;
        std::cin >> delta;
        bit.add(i, delta);
    }
    while (q--) {
        char op;
        int x, y;
        std::cin >> op >> x >> y;
        if (op == 'A') bit.add(x, y);
        else std::cout << bit.prefix(y) - bit.prefix(x - 1) << '\n';
    }
}
