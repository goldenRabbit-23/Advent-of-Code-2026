import sys
import heapq
from collections import deque
from math import prod

DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def shelter_distances(grid):
    """각 칸에서 가장 가까운 대피소까지의 거리를 모든 대피소에서 동시에 시작하는 BFS로 구한다."""
    queue = deque((r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == 'S')
    dist = {pos: 0 for pos in queue}
    while queue:
        r, c = queue.popleft()
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            # 영역은 '#'로 둘러싸여 있으므로 범위 검사가 필요 없다.
            if grid[nr][nc] != '#' and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                queue.append((nr, nc))
    return dist

def min_instructions(region):
    """영역 내 모든 로봇을 동시에 대피소에 넣는 데 필요한 최소 브로드캐스트 명령 수.

    상태는 로봇 위치들의 튜플이고, 명령 하나로 모든 로봇이 같은 방향으로 움직인다.
    로봇이 12대인 영역은 상태 공간이 너무 커서 단순 BFS로는 끝나지 않으므로 A*를 쓴다.
    휴리스틱은 '대피소에서 가장 먼 로봇의 거리'로, 명령 하나에 각 로봇은 최대 한 칸만
    움직이므로 실제 비용을 넘지 않는다(허용적).
    """
    grid = region.splitlines()
    robots = tuple((r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == '@')
    dist = shelter_distances(grid)

    def h(state):
        return max(dist[pos] for pos in state)

    best = {robots: 0}
    heap = [(h(robots), 0, robots)]
    while heap:
        _, d, state = heapq.heappop(heap)
        if d > best[state]:
            continue
        if h(state) == 0:  # 모든 로봇이 대피소에 있음
            return d
        for dr, dc in DIRS:
            # 벽에 막힌 로봇은 제자리에 머문다.
            nxt = tuple(
                (r + dr, c + dc) if grid[r + dr][c + dc] != '#' else (r, c)
                for r, c in state
            )
            if d + 1 < best.get(nxt, float('inf')):
                best[nxt] = d + 1
                heapq.heappush(heap, (d + 1 + h(nxt), d + 1, nxt))
    raise ValueError("모든 로봇을 동시에 대피소에 넣을 수 없음")

def main():
    with open(sys.argv[1]) as f:
        regions = f.read().strip().split('\n\n')

    print(prod(min_instructions(region) for region in regions))

if __name__ == '__main__':
    main()
