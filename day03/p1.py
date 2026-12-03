import sys
from itertools import combinations

def main():
    with open(sys.argv[1]) as f:
        data = f.read().strip().splitlines()

    points = {(r, c) for r, line in enumerate(data) for c, ch in enumerate(line) if ch == '#'}

    # 두 점을 대각선 꼭짓점으로 하는 축 정렬 정사각형을 센다.
    # 정사각형마다 대각선이 2개이므로 2번씩 세어진다.
    count = 0
    for (r1, c1), (r2, c2) in combinations(points, 2):
        if r1 != r2 and abs(r2 - r1) == abs(c2 - c1):
            if (r1, c2) in points and (r2, c1) in points:
                count += 1

    print(count // 2)

if __name__ == '__main__':
    main()
