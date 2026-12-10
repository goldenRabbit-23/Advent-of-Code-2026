import sys
from collections import deque
from math import prod

DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def shelter_distance(grid, start):
    """start에서 가장 가까운 대피소까지의 최단 이동 횟수를 BFS로 구한다."""
    queue = deque([(start, 0)])
    visited = {start}
    while queue:
        (r, c), d = queue.popleft()
        if grid[r][c] == 'S':
            return d
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            # 영역은 '#'로 둘러싸여 있으므로 범위 검사가 필요 없다.
            if grid[nr][nc] != '#' and (nr, nc) not in visited:
                visited.add((nr, nc))
                queue.append(((nr, nc), d + 1))
    raise ValueError(f"{start}에서 도달 가능한 대피소가 없음")

def min_instructions(region):
    """영역 내 모든 로봇을 대피소로 옮기는 데 필요한 최소 명령 수."""
    grid = region.splitlines()
    robots = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == '@']
    return sum(shelter_distance(grid, robot) for robot in robots)

def main():
    with open(sys.argv[1]) as f:
        regions = f.read().strip().split('\n\n')

    print(prod(min_instructions(region) for region in regions))

if __name__ == '__main__':
    main()
