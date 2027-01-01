# OI 山地训练营

作者 [bias_concrete](https://github.com/wanghuimin78) · 8 道练习 · C++17

每道题的题面、题解和测试数据都放在一起。我把提示和完整解法分开折叠了，卡住时可以只看一句提示。

建议把 [第 01 题](problems/01-prefix/README.md) 和 [第 05 题](problems/05-fenwick/README.md) 连着做。两题用的是同一条山路，连样例里的温度都一样。第 05 题多了一行 `A 2 4`，把第二段温差从 −5 改成了 −1。只改一个数，原来存好的前缀和就得从第二项一路改到最后。这时候再看树状数组，就知道它省了哪些事。

[下载题目和自测脚本](https://github.com/wanghuimin78/code/archive/refs/heads/main.zip) · [专题资料](https://github.com/wanghuimin78/OI-Public-Library#readme) · [最近的测试结果](https://github.com/wanghuimin78/code/actions/workflows/check.yml)

## 选一道题

| 编号 | 题目 | 算法 | 题里要留意的地方 |
| --- | --- | --- | --- |
| 01 | [观测站的温差](problems/01-prefix/README.md) | 前缀和 | 试试只查一项，看看下标有没有偏一位 |
| 02 | [顺序装箱](problems/02-capacity/README.md) | 二分答案 · 贪心 | 保持顺序，试出最小的箱子容量 |
| 03 | [雾中信标](problems/03-grid/README.md) | 网格 BFS | 算清从起点到终点走了几步 |
| 04 | [接通营地](problems/04-links/README.md) | 并查集 | 每接通一条路，还剩几个连通块 |
| 05 | [校准观测站](problems/05-fenwick/README.md) | 树状数组 | 在第 01 题的基础上加单点修改 |
| 06 | [登山装备](problems/06-pack/README.md) | 0/1 背包 | 每件装备只能拿一次 |
| 07 | [中继站时延](problems/07-relay/README.md) | Dijkstra | 边数最少的路，时延未必最小 |
| 08 | [重叠信号](problems/08-signal/README.md) | KMP | 在 `abababa` 里找出全部三个 `aba` |

## 怎么测自己的代码

解压后，在 `check.py` 旁边放一份自己的 `my.cpp`。需要 Python 3.10 或更高版本，以及能编译 C++17 的 g++。下面拿第 01 题举例。

```bash
python check.py 1 --source my.cpp --random 50
```

通过时，最后一行会显示 `PASS 3 fixed + 50 random`。如果你还没写程序，直接跑 `python check.py 1` 就能试一下参考解。电脑上只有 `python3` 的话，把命令里的 `python` 换成它就行。

## 样例过了，怎么找错？

拿 [第 06 题](problems/06-pack/README.md) 试试。背包能装 6 公斤，只有一件 2 公斤的装备，价值 5。

```text
1 6
2 5
```

答案是 **5**。如果你算出了 **15**，看看容量循环是不是从小往大写了。算 `dp[4]` 时读到了这一轮刚更新的 `dp[2]`，同一件装备就被装了第二次。

手头没反例时，可以让 [oracles.py](oracles.py) 枚举小数据的所有子集，和自己的程序对拍。

```bash
python check.py 6 --source my.cpp --random 100 --seed 2026
```

遇到错误，脚本会停在第一组失败的数据上。保留题号、随机种子和轮次，用同一版本的 Python 重跑就能复现。要是怀疑自己的写法太慢，试试 `--limits`。例如第 05 题会交替执行 20 万次修改和查询。

<details>
<summary>全部测试、编译器选项和判题规则</summary>

| 想检查什么 | 在仓库根目录运行 |
| --- | --- |
| 8 份参考解的 30 组固定数据 | `python check.py` |
| 每题追加 100 组随机数据和一组[大数据](limits.py) | `python check.py --random 100 --seed 2026 --limits` |
| 自己的树状数组能否跑完大数据 | `python check.py 5 --source my.cpp --limits` |
| 用 clang++ 编译 | `python check.py 1 --cxx clang++` |

只用标准输入输出。编译限时 60 秒，每组运行限时 3 秒。比较时统一 Windows 和 Unix 换行，空格和末尾换行都算。退出码 `0` 表示通过，`1` 表示答错、异常退出或超时，`2` 表示参数、数据、环境或编译出错。

脚本在仓库里创建临时目录，退出时清理。它会以你的权限运行程序，没有沙箱和内存限制，只测可信的代码。大数据的用时受电脑性能影响，本地通过也要再看一下最坏复杂度。

</details>

如果你找到了能卡掉题解的数据，欢迎[把反例贴出来](https://github.com/wanghuimin78/code/issues/new?template=counterexample.md)。能手算出答案的几行输入就很好。补题或改证明可以看[贡献说明](CONTRIBUTING.md)。

手里已有一套数据，可以用 [sample-lab](https://github.com/wanghuimin78/sample-lab) 批量跑，或用 [dupe-audit](https://github.com/wanghuimin78/dupe-audit) 查重。

---

题目、程序和说明的编写用到了 AI。
