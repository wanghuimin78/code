"""Compile and check trusted C++17 solutions on fixed and optional random cases."""
import argparse
from pathlib import Path
import random
import subprocess
import sys
import tempfile

from limits import large_case
from oracles import GENERATORS

ROOT = Path(__file__).resolve().parent


def cases(folder, number, args):
    data = folder / 'cases'
    inputs = sorted(data.glob('*.in'))
    if not inputs or {p.stem for p in inputs} != {p.stem for p in data.glob('*.out')}:
        raise ValueError(f'{data}: missing or unpaired cases')
    for path in inputs:
        yield path.name, path.read_text(encoding='utf8'), path.with_suffix('.out').read_text(encoding='utf8')
    rng = random.Random(f'{args.seed}:{number}')
    for i in range(args.random):
        yield f'random #{i+1} (seed={args.seed})', *GENERATORS[number](rng)
    if args.limits:
        yield 'large case', *large_case(number)


def preview(data):
    if len(data) <= 1000:
        return data
    return data[:1000] + f'... ({len(data)} characters, see limits.py)\n'


def explain(answer, actual):
    expected = answer.encode()
    if actual == expected:
        return 'output matched, but the program exited abnormally'
    if max(len(expected), len(actual)) <= 1000:
        return f'expected: {expected!r}\nactual:   {actual!r}'
    pos = next((i for i, (a, b) in enumerate(zip(expected, actual)) if a != b),
               min(len(expected), len(actual)))
    window = slice(max(0, pos - 32), pos + 64)
    return (f'first difference at byte {pos + 1}\n'
            f'expected near mismatch: {expected[window]!r}\n'
            f'actual near mismatch:   {actual[window]!r}')


def check(number, args, build):
    folder, = (ROOT / 'problems').glob(f'{number:02d}-*')
    src = args.source or folder / 'solution.cpp'
    exe = build / f'task{number}.exe'
    print(f'{folder.name}: compiling {src.name}', flush=True)
    subprocess.run([args.cxx, '-std=c++17', '-O2', '-Wall', '-Wextra', '-pedantic',
                    src.resolve(), '-o', exe], check=True, timeout=60)
    count = 0
    for label, data, answer in cases(folder, number, args):
        try:
            result = subprocess.run([exe], input=data.encode(), capture_output=True,
                                    cwd=build, timeout=3)
        except subprocess.TimeoutExpired:
            print(f'TIMEOUT {label}\ninput:\n{preview(data)}')
            return False
        actual = result.stdout.replace(b'\r\n', b'\n')
        if result.returncode or actual != answer.encode():
            print(f'FAIL {label} (exit {result.returncode})\ninput:\n{preview(data)}'
                  f'{explain(answer, actual)}')
            if result.stderr:
                print(f'stderr: {result.stderr[:1000]!r}')
            return False
        count += 1
    detail = ' + 1 large' if args.limits else ''
    print(f'PASS {count - args.random - int(args.limits)} fixed + {args.random} random{detail}')
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('problem', nargs='?', type=int, choices=sorted(GENERATORS))
    parser.add_argument('--source', type=Path, help='your solution, requires a problem number')
    parser.add_argument('--random', type=int, default=0, help='random trials per problem')
    parser.add_argument('--limits', action='store_true', help='add one near-limit case per problem')
    parser.add_argument('--seed', type=int, default=42)
    parser.add_argument('--cxx', default='g++', help='path to a C++17 compiler')
    args = parser.parse_args()
    if args.source and not args.problem:
        parser.error('specify a problem number with --source')
    if args.random < 0:
        parser.error('--random must be nonnegative')
    try:
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            for number in ([args.problem] if args.problem else sorted(GENERATORS)):
                if not check(number, args, Path(tmp)):
                    return 1
    except (OSError, subprocess.SubprocessError, ValueError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
