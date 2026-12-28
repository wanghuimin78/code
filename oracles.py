"""Small independent oracles for randomized differential testing."""
from itertools import combinations, product


def row(values):
    return ' '.join(map(str, values))


def case(lines, answers):
    return '\n'.join(lines) + '\n', '\n'.join(map(str, answers)) + '\n'


def ranges(rng, dynamic):
    n, q = rng.randint(1, 15), rng.randint(1, 20)
    values = [rng.randint(-20, 20) for _ in range(n)]
    lines, answers = [f'{n} {q}', row(values)], []
    for step in range(q):
        left = rng.randint(1, n)
        if dynamic and step < q - 1 and rng.random() < 0.5:
            delta = rng.randint(-20, 20)
            lines.append(f'A {left} {delta}')
            values[left - 1] += delta
        else:
            right = rng.randint(left, n)
            lines.append(('Q ' if dynamic else '') + f'{left} {right}')
            answers.append(sum(values[left - 1:right]))
    return case(lines, answers)


def capacity(rng):
    n = rng.randint(1, 10)
    k = rng.randint(1, n)
    weights = [rng.randint(1, 50) for _ in range(n)]
    best = sum(weights)
    for count in range(k):
        for cuts in combinations(range(1, n), count):
            ends = (0, *cuts, n)
            best = min(best, max(sum(weights[a:b]) for a, b in zip(ends, ends[1:])))
    return case([f'{n} {k}', row(weights)], [best])


def grid(rng):
    n, m = rng.randint(1, 6), rng.randint(2, 6)
    cells = list(product(range(n), range(m)))
    start, target = rng.sample(cells, 2)
    board = {p: rng.choice('..#') for p in cells}
    board[start], board[target] = 'S', 'T'
    lines = [f'{n} {m}'] + [''.join(board[i, j] for j in range(m)) for i in range(n)]
    dist = {start: 0}
    # Repeat relaxations without using a BFS queue.
    for _ in cells:
        prev = dist.copy()
        for (i, j), d in prev.items():
            for p in [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]:
                if board.get(p, '#') != '#':
                    dist[p] = min(dist.get(p, n*m), d + 1)
        if prev == dist:
            break
    return case(lines, [dist.get(target, -1)])


def links(rng):
    n, m = rng.randint(1, 10), rng.randint(1, 20)
    lines, answers = [f'{n} {m}'], []
    labels = list(range(n))
    for _ in range(m):
        a, b = rng.randrange(n), rng.randrange(n)
        lines.append(f'{a+1} {b+1}')
        labels = [labels[a] if x == labels[b] else x for x in labels]
        answers.append(len(set(labels)))
    return case(lines, answers)


def pack(rng):
    n, cap = rng.randint(1, 10), rng.randint(1, 20)
    items = [(rng.randint(1, 24), rng.randint(1, 50)) for _ in range(n)]
    best = 0
    for k in range(1, n + 1):
        for subset in combinations(items, k):
            if sum(w for w, v in subset) <= cap:
                best = max(best, sum(v for w, v in subset))
    return case([f'{n} {cap}', *map(row, items)], [best])


def relay(rng):
    n, m = rng.randint(1, 9), rng.randint(0, 30)
    s = rng.randrange(n)
    lines = [f'{n} {m} {s+1}']
    inf = float('inf')
    dist = [[0 if i == j else inf for j in range(n)] for i in range(n)]
    for _ in range(m):
        u, v, w = rng.randrange(n), rng.randrange(n), rng.randint(0, 20)
        lines.append(f'{u+1} {v+1} {w}')
        dist[u][v] = min(dist[u][v], w)
    for k, i, j in product(range(n), repeat=3):
        dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
    return case(lines, [row(-1 if d == inf else d for d in dist[s])])


def signal(rng):
    text = ''.join(rng.choices('aab', k=rng.randint(1, 40)))
    pattern = ''.join(rng.choices('aab', k=rng.randint(1, 9)))
    return case([text, pattern], [sum(text.startswith(pattern, i) for i in range(len(text)))])


GENERATORS = {
    1: lambda rng: ranges(rng, False),
    2: capacity,
    3: grid,
    4: links,
    5: lambda rng: ranges(rng, True),
    6: pack,
    7: relay,
    8: signal,
}
