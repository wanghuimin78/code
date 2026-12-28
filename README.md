# OI 山地训练营

[![自动测试](https://github.com/wanghuimin78/code/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/wanghuimin78/code/actions/workflows/check.yml)

**8 道信息学竞赛练习，从前缀和写到最短路与字符串匹配。** 每题都有独立题面、分层提示、正确性证明和可直接编译的 C++17 程序。先自己写，再用固定样例和随机对拍找出反例。

[开始第 01 题](problems/01-prefix/README.md)　·　[下载完整训练包](https://github.com/wanghuimin78/code/archive/refs/heads/main.zip)　·　[查专题资料](https://github.com/wanghuimin78/OI-Public-Library#readme)　·　[反馈错题](https://github.com/wanghuimin78/code/issues/new)

## 第一次训练

先做一道心算题。山路上五段温度变化依次是 `3 -5 2 7 -1`。只走第 2 到第 5 段，气温总共变了多少？如果有 20 万次这样的询问，你会预先算出哪些数？

打开[观测站的温差](problems/01-prefix/README.md)，把解法写成 `my.cpp`。将文件放在解压后的训练包根目录，在有 `check.py` 的目录打开终端。需要 **Python 3.10+** 和支持 C++17 的 **g++**，无需安装 Python 包。

```bash
python check.py 1 --source my.cpp --random 50
```

还没写代码？运行 `python check.py 1` 可先验证参考程序。若系统使用 `python3`，请将命令中的 `python` 换成 `python3`。

## 选题地图

| 编号 | 题面 | 训练重点 | 做完后，试着回答 |
| :--: | :-- | :-- | :-- |
| 01 | [观测站的温差](problems/01-prefix/README.md) | 前缀和 | 静态区间和为什么可以只做一次减法？ |
| 02 | [顺序装箱](problems/02-capacity/README.md) | 二分答案 · 贪心 | 怎样把最小化最大值变成一次可行性判断？ |
| 03 | [雾中信标](problems/03-grid/README.md) | 网格 BFS | 什么时候第一次到达就一定最短？ |
| 04 | [接通营地](problems/04-links/README.md) | 并查集 | 只加边时，怎样实时维护连通块数？ |
| 05 | [校准观测站](problems/05-fenwick/README.md) | 树状数组 | 单点修正与区间求和交替出现时，如何避免重算？ |
| 06 | [登山装备](problems/06-pack/README.md) | 0/1 背包 | 为什么把容量循环反过来就能防止重复选取？ |
| 07 | [中继站时延](problems/07-relay/README.md) | Dijkstra | 有非负边权时，什么时候才能确定最短距离？ |
| 08 | [重叠信号](problems/08-signal/README.md) | KMP | 一次匹配成功后，哪些字符还能继续使用？ |

**按兴趣选路线**

- **区间查询**　01 → 05。先做静态查询，再加入修改，比较两种数据结构的代价。
- **图论**　03 → 04 → 07。区分最少步数、是否连通和最小总权重。
- **最优化**　02 → 06。比较必须保持顺序的装箱和允许自由选择的背包。
- **字符串**　08。先用逐位置比较验证答案，再解释失配时为什么可以跳过一些位置。

## 怎样对拍

对拍就是让两个思路不同的程序解同一组数据，再比较答案。这里用[朴素算法](oracles.py)计算小数据答案，例如枚举切分点验证二分答案、枚举子集验证背包、用 Floyd 算法验证最短路。

| 任务 | 在仓库根目录执行 |
| --- | --- |
| 检查全部 30 组固定数据 | `python check.py` |
| 给每题追加 100 组随机数据 | `python check.py --random 100 --seed 2026` |
| 每题追加 1 组大规模测试 | `python check.py --limits` |
| 只测自己的背包程序 | `python check.py 6 --source my.cpp --random 100 --seed 2026` |
| 使用其他编译器 | `python check.py 1 --cxx clang++` |

第一题加 50 组随机数据全部正确时，最后一行是 `PASS 3 fixed + 50 random`。程序遇到首个失败就停下。记录题号、命令和失败输入，在相同 Python 版本下用同一种子复现。调试时把输入缩到最短，再把它留作回归用例。

<details>
<summary>判定规则、运行环境和限制</summary>

- 只用标准输入输出。每组独立运行，单组限时 3 秒，编译限时 60 秒。忽略 Windows 与 Unix 换行差异，保留空格和末尾换行。
- 退出码 0 表示全部通过，1 表示答案不符、程序异常或运行超时，2 表示参数、数据、环境或编译错误。
- 脚本在仓库下创建临时目录，离开时清理。它没有沙箱或内存限制，会在本机权限下编译并运行程序。只测试可信代码，避免无限输出。
- 小规模随机测试不能证明复杂度，也不能代替正式评测。请结合题面上限检查整型范围、内存和最坏时间。

</details>

## 通过小样例之后

用 `python check.py 5 --source my.cpp --limits` 试试第 05 题。程序会交替修改和查询共 20 万次。逐次重算整段的做法在小样例里看不出问题，到了这组数据就要访问约 200 亿个数组元素。

[大规模用例](limits.py) 在运行时生成，答案由数据的特殊结构直接推导。比如 1000 × 1000 的空地图从左上角走到右下角，最短路恰好是 1998 步。限时受本机性能影响，通过这些用例不能保证在其他评测环境中也能通过。

## 一起完善这套训练

欢迎带着一个能触发错误的输入来[提 Issue](https://github.com/wanghuimin78/code/issues/new)，也欢迎[贡献例题、证明和测试](CONTRIBUTING.md)。请尊重赛事规则和原作者授权，练习时先独立思考，再对照题解。

**配套工具**　[sample-lab](https://github.com/wanghuimin78/sample-lab#readme) 支持批量测试和[历史 USACO 数据](https://github.com/wanghuimin78/OI-Public-Library/blob/master/USACO-INDEX.md)。[dupe-audit](https://github.com/wanghuimin78/dupe-audit#readme) 可以只核查重复的 `.in` 文件。

本仓库的训练题、程序和说明由 AI 辅助编写。欢迎指出证明漏洞，补充更小的反例。
