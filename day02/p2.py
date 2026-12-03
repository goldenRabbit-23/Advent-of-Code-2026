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

    # 한 걸음은 같은 지점으로 갈 때 최대(한 바퀴)이고, 다른 지점으로 갈 때는
    # 뒤로 물러난 칸 수만큼 손해를 본다. 출발점 r부터 원을 거꾸로 도는 순서
    # (r, v, b, g, y, o)로 같은 지점끼리 몰아서 방문하면 손해가 최소가 된다.
    n = len(WAYPOINTS)
    order = sorted(program, key=lambda p: -WAYPOINTS.index(p) % n)
    print(travel(order))

if __name__ == '__main__':
    main()
