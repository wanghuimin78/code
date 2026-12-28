"""Deterministic large cases with closed-form answers. No large fixtures on disk."""


def large_case(number):
    n = 200_000
    big = 10**9

    if number == 1:
        # Query every suffix of the constant array.
        queries = ''.join(f'{i} {n}\n' for i in range(1, n + 1))
        answer = ''.join(f'{k * big}\n' for k in range(n, 0, -1))
        return f'{n} {n}\n' + ' '.join([str(big)] * n) + '\n' + queries, answer

    if number == 2:
        # With three boxes the heaviest must contain ceil(n/3) objects.
        return f'{n} 3\n' + ' '.join([str(big)] * n) + '\n', f'{(n + 2) // 3 * big}\n'

    if number == 3:
        # Empty grid, opposite corners: Manhattan distance is attainable.
        side = 1000
        row = '.' * side
        grid = 'S' + row[1:] + '\n' + (row + '\n') * (side - 2) + row[:-1] + 'T\n'
        return f'{side} {side}\n{grid}', f'{2 * (side - 1)}\n'

    if number == 4:
        # A spanning path and one redundant edge.
        edges = ''.join(f'{i} {i+1}\n' for i in range(1, n)) + f'1 {n}\n'
        answer = ''.join(f'{i}\n' for i in range(n - 1, 0, -1)) + '1\n'
        return f'{n} {n}\n{edges}', answer

    if number == 5:
        # Alternate point updates and full-array sums.
        queries = ''.join(f'A {i} {big}\nQ 1 {n}\n' for i in range(1, n // 2 + 1))
        answer = ''.join(f'{i * big}\n' for i in range(1, n // 2 + 1))
        return f'{n} {n}\n' + ' '.join(['0'] * n) + '\n' + queries, answer

    if number == 6:
        # All items fit, but reusing items would yield an invalid higher value.
        return '500 20000\n' + f'39 {big}\n' * 500, f'{500 * big}\n'

    if number == 7:
        # Parallel arcs: only the cheaper one belongs on a shortest path.
        edges = ''.join(f'{i} {i+1} {big}\n{i} {i+1} {big-1}\n' for i in range(1, n))
        answer = ' '.join(str(i * (big - 1)) for i in range(n)) + '\n'
        return f'{n} {2*n-2} 1\n{edges}', answer

    if number == 8:
        # Every possible starting position matches, including overlaps.
        return 'a' * 1_000_000 + '\n' + 'a' * 500_000 + '\n', '500001\n'

    raise ValueError(f'No large case defined for problem {number}')
