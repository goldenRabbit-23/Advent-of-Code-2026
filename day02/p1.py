import sys

WAYPOINTS = "roygbv"

def travel(program):
    """r에서 출발해 program 순서대로 원형 경로를 정방향으로 이동한 총 거리.
    같은 지점으로 가면 한 바퀴(len(WAYPOINTS))를 돈다."""
    n = len(WAYPOINTS)
    distance = 0
    cur = 0
    for p in program:
        nxt = WAYPOINTS.index(p)
        distance += (nxt - cur - 1) % n + 1
        cur = nxt
    return distance

def main():
    with open(sys.argv[1]) as f:
        program = f.read().strip()

    print(travel(program))

if __name__ == '__main__':
    main()
