import sys
from collections import defaultdict, deque
from itertools import product
from math import isqrt

ANCHORS = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
TARGET = 2026

def parse(data):
    graph = defaultdict(set)
    for line in data:
        a, rest = line.split('-')
        for b in rest.split(','):
            graph[int(a)].add(int(b))
            graph[int(b)].add(int(a))
    return graph

def bfs(graph, start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                queue.append(v)
    return dist

def grid_position(graph):
    # 모서리 a를 (0, 0), 같은 변의 이웃 모서리 b를 (0, k-1)로 둔다.
    # 점 (r, c)에서 da = r + c, db = r + (k-1-c)이므로 r, c를 풀 수 있다.
    k = isqrt(len(graph))
    corners = [v for v in graph if len(graph[v]) == 2]
    da = bfs(graph, corners[0])
    b = next(c for c in corners if da[c] == k - 1)
    db = bfs(graph, b)
    return {v: ((da[v] + db[v] - (k - 1)) // 2, (da[v] - db[v] + (k - 1)) // 2) for v in graph}

def orient(pos, anchors):
    # 회전/뒤집기 8가지 중 기준점들이 모두 맞는 것을 찾아 평행이동까지 정한다.
    first = next(iter(anchors))
    for swap, sx, sy in product((False, True), (1, -1), (1, -1)):
        def rot(p):
            r, c = (p[1], p[0]) if swap else p
            return sx * r, sy * c
        fr, fc = rot(pos[first])
        ox, oy = anchors[first][0] - fr, anchors[first][1] - fc
        place = lambda p: (rot(p)[0] + ox, rot(p)[1] + oy)
        if all(place(pos[v]) == xy for v, xy in anchors.items()):
            return place
    raise ValueError('기준점에 맞는 방향이 없습니다')

def main():
    with open(sys.argv[1]) as f:
        data = f.read().strip().splitlines()

    pos = grid_position(parse(data))
    x, y = orient(pos, ANCHORS)(pos[TARGET])
    print(f'{x},{y}')

if __name__ == '__main__':
    main()
