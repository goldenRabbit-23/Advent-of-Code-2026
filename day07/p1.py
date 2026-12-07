import sys
from functools import cache

def main():
    with open(sys.argv[1]) as f:
        data = f.read().strip().splitlines()

    # 이름 → 정의를 나눈 토큰. 같은 이름이 여러 번 나오면 마지막 정의를 쓴다.
    rules = {line.split()[0]: line.split() for line in data}

    @cache
    def locate(name):
        t = rules[name]
        if t[2] == 'at':                 # A is at x,y
            return tuple(map(int, t[3].split(',')))
        if t[2] == 'between':            # Z is between A and B
            (ax, ay), (bx, by) = locate(t[3]), locate(t[5])
            return (ax + bx) // 2, (ay + by) // 2
        dx, dy = map(int, t[2].split(','))   # Y is dx,dy from X
        x, y = locate(t[4])
        return x + dx, y + dy

    print(','.join(map(str, locate('SHOVEL'))))

if __name__ == '__main__':
    main()
