import sys
from collections import deque

# 각 트레이스가 연결되는 방향
CONNECTS = {
    '|': {'U', 'D'},
    '-': {'L', 'R'},
    'F': {'D', 'R'},
    '7': {'D', 'L'},
    'L': {'U', 'R'},
    'J': {'U', 'L'},
}
SHAPE = {frozenset(conn): s for s, conn in CONNECTS.items()}

# 출력 시간(마이크로초)
COSTS = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

# 방향 -> (dr, dc)
DIRS = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}

def main():
    with open(sys.argv[1]) as f:
        grid = f.read().strip().splitlines()
    rows, cols = len(grid), len(grid[0])

    def neighbors(p):
        """p와 경계를 공유하는 (방향, 이웃 칸, 경계 키)들. 바깥과 # 쪽은 경계가 없다."""
        r, c = p
        for d, (dr, dc) in DIRS.items():
            q = (r + dr, c + dc)
            if 0 <= q[0] < rows and 0 <= q[1] < cols and grid[q[0]][q[1]] != '#':
                yield d, q, (min(p, q), max(p, q))

    cells = [(r, c) for r in range(rows) for c in range(cols) if grid[r][c] != '#']

    # E[(a, b)] = None / 0 / 1   이웃한 두 칸 a, b 사이 경계 (모름 / 끊김 / 연결)
    # end[x] = y                 x가 조각의 끝점이면 y는 반대쪽 끝점
    E = {key: None for p in cells for _, _, key in neighbors(p)}
    end = {}
    queue = deque()  # 다시 검사할 칸
    linked = 0       # 연결된 경계 수. 루프가 모든 칸을 지나면 칸 수와 같아진다.

    def set_edge(key, v):
        """경계를 v로 정하고 양쪽 칸을 다시 검사하도록 큐에 넣는다. 이미 정해졌으면 건너뛴다."""
        if E[key] is not None:
            return
        E[key] = v
        queue.extend(key)
        if v == 1:
            connect(*key)

    def connect(a, b):
        """a-b 연결로 두 조각을 하나로 합친다."""
        nonlocal linked
        linked += 1
        ea = end.pop(a, a)  # a 조각의 반대쪽 끝 (a가 혼자면 a 자신)
        eb = end.pop(b, b)
        if ea == b:
            # 같은 조각의 두 끝을 이었다 → 루프가 닫힘. 모든 칸을 지났을 때만 허용된다.
            if linked != len(cells):
                raise ValueError(f'작은 루프가 닫힘: {a} - {b}')
            return
        end[ea], end[eb] = eb, ea
        # 규칙 3: 새 조각의 두 끝이 이웃이면 그 사이를 끊는다. (마지막 연결이면 예외)
        key = (min(ea, eb), max(ea, eb))
        if key in E and linked < len(cells) - 1:
            set_edge(key, 0)

    # 원래 있는 타일의 경계부터 채운다.
    for p in cells:
        tile = grid[p[0]][p[1]]
        if tile in CONNECTS:
            for d, _, key in neighbors(p):
                set_edge(key, 1 if d in CONNECTS[tile] else 0)

    # 모든 칸이 정확히 2개의 경계와 연결되도록 전파한다.
    queue.extend(cells)
    while queue:
        p = queue.popleft()
        keys = [key for _, _, key in neighbors(p)]
        ones = sum(E[k] == 1 for k in keys)
        unknown = [k for k in keys if E[k] is None]
        if ones > 2 or ones + len(unknown) < 2:
            raise ValueError(f'모순: {p}')
        if unknown and ones == 2:                    # 규칙 1: 연결 2개 → 나머지 끊기
            for k in unknown:
                set_edge(k, 0)
        elif unknown and ones + len(unknown) == 2:   # 규칙 2: 남은 2개 → 모두 연결
            for k in unknown:
                set_edge(k, 1)

    assert all(v is not None for v in E.values()), '전파만으로 다 정해지지 않음'

    # 위치 계수: 1 + (위쪽 칸 수) + 1000 * (왼쪽 칸 수)
    total = 0
    for p in cells:
        shape = SHAPE[frozenset(d for d, _, key in neighbors(p) if E[key] == 1)]
        total += COSTS[shape] * (1 + p[0] + 1000 * p[1])
    print(total)

if __name__ == '__main__':
    main()
