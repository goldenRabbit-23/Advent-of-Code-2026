import sys
import heapq
from math import prod

DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def min_instructions(region):
    """영역 내 모든 로봇을 동시에 대피소에 넣는 데 필요한 최소 브로드캐스트 명령 수.

    상태는 로봇 위치들의 튜플이고, 명령 하나로 모든 로봇이 같은 방향으로 움직인다.
    다익스트라로 탐색한다. 모든 간선(명령)의 비용은 1이다.

    [교육용] p2.py(A*)에서 휴리스틱만 뺀 비교용 구현이다. 간선 비용이 모두 1이라
    사실상 BFS와 같고, 시작 상태에서 가까운 상태부터 전부 훑는다. 상태 수는 로봇 수에
    따라 기하급수적으로 늘어나므로 로봇이 많은 영역에서는 사실상 풀 수 없다(infeasible).
    실측(입력 기준):
      - 로봇 5대 영역: 41초, 약 621만 상태, 메모리 3.5GB (A*는 0.12초, 약 3만 상태)
      - 로봇 12대 영역: 10분 안에 끝나지 않음 (A*는 0.32초, 약 4.5만 상태)
    따라서 실제 입력의 정답은 p2.py로 구해야 한다.
    """
    grid = region.splitlines()
    robots = tuple((r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == '@')
    best = {robots: 0}
    heap = [(0, robots)]
    while heap:
        d, state = heapq.heappop(heap)
        if d > best[state]:
            continue
        if all(grid[r][c] == 'S' for r, c in state):  # 모든 로봇이 대피소에 있음
            return d
        for dr, dc in DIRS:
            # 벽에 막힌 로봇은 제자리에 머문다.
            nxt = tuple(
                (r + dr, c + dc) if grid[r + dr][c + dc] != '#' else (r, c)
                for r, c in state
            )
            if d + 1 < best.get(nxt, float('inf')):
                best[nxt] = d + 1
                heapq.heappush(heap, (d + 1, nxt))
    raise ValueError("모든 로봇을 동시에 대피소에 넣을 수 없음")

def main():
    with open(sys.argv[1]) as f:
        regions = f.read().strip().split('\n\n')

    print(prod(min_instructions(region) for region in regions))

if __name__ == '__main__':
    main()
