import sys
from itertools import combinations

def main():
    with open(sys.argv[1]) as f:
        data = f.read().strip().splitlines()

    points = {(r, c) for r, line in enumerate(data) for c, ch in enumerate(line) if ch == '#'}

    # 두 점을 한 변으로 하는 정사각형(회전 포함)을 변의 양쪽에서 찾는다.
    # 정사각형마다 변이 4개이므로 4번씩 세어진다.
    count = 0
    for (r1, c1), (r2, c2) in combinations(points, 2):
        dr, dc = r2 - r1, c2 - c1
        for s in (1, -1):
            if (r2 - s * dc, c2 + s * dr) in points and (r1 - s * dc, c1 + s * dr) in points:
                count += 1

    print(count // 4)

if __name__ == '__main__':
    main()
