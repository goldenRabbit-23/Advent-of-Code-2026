import sys

# 각 트레이스가 연결되는 방향
CONNECTS = {
    '|': {'U', 'D'},
    '-': {'L', 'R'},
    'F': {'D', 'R'},
    '7': {'D', 'L'},
    'L': {'U', 'R'},
    'J': {'U', 'L'},
}

# 출력 시간(마이크로초)
COSTS = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

# 방향 -> (dr, dc, 반대 방향)
DIRS = {
    'U': (-1, 0, 'D'),
    'D': (1, 0, 'U'),
    'L': (0, -1, 'R'),
    'R': (0, 1, 'L'),
}

def main():
    with open(sys.argv[1]) as f:
        grid = [list(line) for line in f.read().strip().splitlines()]
    rows, cols = len(grid), len(grid[0])

    def deduce(r, c):
        """(r, c)의 손상된 트레이스가 가질 수 있는 모양이 하나뿐이면 그 모양을, 아니면 None을 반환한다."""
        must, cannot = set(), set()
        for d, (dr, dc, back) in DIRS.items():
            nr, nc = r + dr, c + dc
            if not (0 <= nr < rows and 0 <= nc < cols) or grid[nr][nc] == '#':
                cannot.add(d)
            elif grid[nr][nc] in CONNECTS:
                # 이웃이 이쪽으로 연결되면 반드시 연결, 아니면 연결 불가
                (must if back in CONNECTS[grid[nr][nc]] else cannot).add(d)
            # 이웃이 '.'이면 아직 알 수 없음

        candidates = [s for s, conn in CONNECTS.items() if must <= conn and not (cannot & conn)]
        return candidates[0] if len(candidates) == 1 else None

    # 더 이상 추론할 수 있는 칸이 없을 때까지 반복한다.
    updated = True
    while updated:
        updated = False
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '.' and (shape := deduce(r, c)):
                    grid[r][c] = shape
                    updated = True

    # 위치 계수: 1 + (위쪽 칸 수) + 1000 * (왼쪽 칸 수)
    print(sum(
        COSTS[ch] * (1 + r + 1000 * c)
        for r, row in enumerate(grid)
        for c, ch in enumerate(row)
        if ch in COSTS
    ))

if __name__ == '__main__':
    main()
