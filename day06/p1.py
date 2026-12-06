import sys
from collections import defaultdict, deque
from math import isqrt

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

def main():
    with open(sys.argv[1]) as f:
        data = f.read().strip().splitlines()

    graph = parse(data)
    k = isqrt(len(graph))  # k x k 격자

    # 모서리는 연결이 2개인 꼭짓점 4개다.
    # 정가운데 점은 네 모서리까지의 거리가 모두 k - 1이다.
    corners = [v for v in graph if len(graph[v]) == 2]
    distances = [bfs(graph, c) for c in corners]
    print(next(v for v in graph if all(d[v] == k - 1 for d in distances)))

if __name__ == '__main__':
    main()
