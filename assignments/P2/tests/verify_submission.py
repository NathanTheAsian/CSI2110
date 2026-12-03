"""Compile and independently check the supplied inputs and additional fixtures.

Run from any directory with Python 3 and a JDK on PATH. Expected connectivity
comes from BFS, distances from Floyd-Warshall, and critical roads from removing
each edge and repeating BFS. Equal-cost routes need not have identical vertices.
"""
import ast
from collections import deque
from pathlib import Path
import random
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
TESTS = ROOT / 'tests'
INF = 10**30


def fixture(name, n, m, weights, queries, stages, shuffle=False):
    roads = []
    for u in range(n * m):
        if u % m + 1 < m:
            roads.append((u, u + 1, weights(u, u + 1)))
        if u // m + 1 < n:
            roads.append((u, u + m, weights(u, u + m)))
    if shuffle:
        random.Random(2110).shuffle(roads)
    lines = [f'{n} {m}'] + [' '.join(map(str, r)) for r in roads]
    lines += [str(len(queries))] + [f'{s} {t}' for s, t in queries]
    for stage in stages:
        lines += [f'STAGE {len(stage)}'] + [f'{v // m} {v % m}' for v in stage]
    (TESTS / f'{name}.txt').write_text('\n'.join(lines + ['END']) + '\n')


def pairs(items):
    return '[' + ','.join(f'({u},{v})' for u, v in items) + ']'


def oracle(path):
    lines = iter(path.read_text().splitlines())
    n, m = map(int, next(lines).split())
    size = n * m
    roads = [tuple(map(int, next(lines).split()))
             for _ in range(n * (m - 1) + (n - 1) * m)]
    queries = [tuple(map(int, next(lines).split())) for _ in range(int(next(lines)))]
    stages = [[]]
    for line in lines:
        if line == 'END':
            break
        count = int(line.split()[1])
        stages.append([tuple(map(int, next(lines).split())) for _ in range(count)])
    opened = set()
    output, route_checks = [], {}
    for stage_number, repairs in enumerate(stages):
        opened.update(r * m + c for r, c in repairs)
        adjacency = [[] for _ in range(size)]
        active = [(u, v, w) for u, v, w in roads if u in opened and v in opened]
        for u, v, w in active:
            adjacency[u].append(v)
            adjacency[v].append(u)

        def reachable(source, removed=None):
            if source not in opened:
                return set()
            seen, queue = {source}, deque([source])
            while queue:
                u = queue.popleft()
                for v in adjacency[u]:
                    if (min(u, v), max(u, v)) == removed or v in seen:
                        continue
                    seen.add(v)
                    queue.append(v)
            return seen

        components, visited = [], set()
        for u in sorted(opened):
            if u not in visited:
                component = reachable(u)
                visited.update(component)
                components.append((u, len(component)))
        distance = [[INF] * size for _ in range(size)]
        step = [[-1] * size for _ in range(size)]
        for u in opened:
            distance[u][u] = 0
        for u, v, w in active:
            distance[u][v] = distance[v][u] = w
            step[u][v], step[v][u] = v, u
        for k in sorted(opened):
            dk = distance[k]
            for u in sorted(opened):
                du = distance[u]
                if du[k] == INF:
                    continue
                through = du[k]
                for v in sorted(opened):
                    candidate = through + dk[v]
                    if candidate < du[v]:
                        du[v] = candidate
                        step[u][v] = step[u][k]
        connected = [t in reachable(s) for s, t in queries]
        if stage_number:
            output.append('')
        output += [f'Stage {stage_number}',
                   f'Connectivity: opened={len(opened)} count={len(components)} components={pairs(components)}',
                   '  ' + ' '.join(f'({s},{t})={int(c)}' for (s, t), c in zip(queries, connected)),
                   'Fastest routes:']
        weights = {(u, v): w for u, v, w in active}
        weights.update({(v, u): w for u, v, w in active})
        for (s, t), c in zip(queries, connected):
            if not c:
                output.append(f'  ({s},{t}): -1')
                continue
            route = [s]
            while route[-1] != t:
                route.append(step[route[-1]][t])
            route_checks[len(output)] = (s, t, distance[s][t], weights, opened.copy())
            output.append(f'  ({s},{t}): time={distance[s][t]} route={str(route).replace(" ", "")}')
        output.append('Critical roads:')
        for (s, t), c in zip(queries, connected):
            critical = sorted((u, v) for u, v, _ in active if t not in reachable(s, (u, v))) if c else []
            output.append(f'  ({s},{t}): ' + (pairs(critical) if c else '-1'))
    return output, route_checks


def check(path, classes, additional=False):
    result = subprocess.run(['java', '-cp', str(classes), 'TestGridNetwork'],
                            input=path.read_text(), text=True, capture_output=True, check=True)
    assert not result.stderr, result.stderr
    expected, route_checks = oracle(path)
    actual = result.stdout.splitlines()
    assert len(actual) == len(expected), f'{path.name}: wrong number of output lines'
    for index, (a, e) in enumerate(zip(actual, expected)):
        if index not in route_checks:
            assert a == e, f'{path.name}:{index + 1}: expected {e!r}, got {a!r}'
            continue
        s, t, cost, weights, opened = route_checks[index]
        match = re.fullmatch(r'  \((\d+),(\d+)\): time=(\d+) route=(\[.*\])', a)
        assert match and tuple(map(int, match.groups()[:3])) == (s, t, cost), a
        route = ast.literal_eval(match[4])
        assert route[0] == s and route[-1] == t and len(set(route)) == len(route), a
        assert set(route) <= opened, a
        assert sum(weights[u, v] for u, v in zip(route, route[1:])) == cost, a
    path.with_name(path.stem + '-output.txt').write_text(result.stdout, encoding='utf-8')
    if additional:
        path.with_name(path.stem + '-expected.txt').write_text('\n'.join(expected) + '\n', encoding='utf-8')
    count = sum(line.startswith('Stage ') for line in actual)
    print(f'{path.name}: PASS ({count} stages; connectivity, minimum times, routes, critical roads)')


def main():
    fixture('single-vertex', 1, 1, lambda u, v: 1, [(0, 0)], [[0], [0, 0]])
    fixture('cycle-and-isolates', 2, 2, lambda u, v: 1,
            [(0, 3), (0, 0), (1, 2), (3, 0)], [[0, 3, 0], [1], [2]], True)
    fixture('long-chain', 1, 400, lambda u, v: 1_000_000_000,
            [(0, 399), (399, 0), (200, 200)], [list(range(400))], True)
    rng = random.Random(2110)
    openings = list(range(20))
    rng.shuffle(openings)
    fixture('mixed-stages', 4, 5, lambda u, v: rng.randint(1, 100),
            [(u, 19 - u) for u in range(20)],
            [openings[i:i + 3] + [openings[i]] for i in range(0, 20, 3)], True)
    with tempfile.TemporaryDirectory(prefix='p2-check-') as directory:
        classes = Path(directory)
        sources = list(ROOT.glob('*.java')) + list((ROOT / 'net/datastructures').glob('*.java'))
        sources += [TESTS / 'CriticalRoadsCheck.java']
        subprocess.run(['javac', '--release', '8', '-d', str(classes)] + list(map(str, sources)), check=True)
        print('Compilation: PASS (Java 8 compatibility)')
        for name in ['sample'] + [f'test{i}' for i in range(1, 9)]:
            check(ROOT / f'{name}.txt', classes)
        for name in ['single-vertex', 'cycle-and-isolates', 'long-chain', 'mixed-stages']:
            check(TESTS / f'{name}.txt', classes, True)
        result = subprocess.run(['java', '-cp', str(classes), 'CriticalRoadsCheck'],
                                text=True, capture_output=True, check=True)
        expected = 'Passed 41472 exhaustive comparisons and 400-vertex chain.\n'
        assert result.stdout == expected and not result.stderr
        (TESTS / 'exhaustive-expected.txt').write_text(expected)
        (TESTS / 'exhaustive-output.txt').write_text(result.stdout)
        print(result.stdout.strip())


if __name__ == '__main__':
    main()
