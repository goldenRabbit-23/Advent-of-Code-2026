import sys
from z3 import Reals, Solver, Or, sat, unsat

def main():
    with open(sys.argv[1]) as f:
        data = f.read().strip().splitlines()

    # X는 SHOVEL처럼 차례로 따라갈 수 없다(FRG가 정의되지 않음).
    # 모든 줄을 제약 조건으로 넣고 한꺼번에 푼다. 정의되지 않은 위치는
    # 정수가 아닐 수도 있어서 Int가 아니라 Real을 쓴다.
    s = Solver()
    var = lambda name: Reals(f'{name}_x {name}_y')

    for line in data:
        t = line.split()
        if t[2] == 'at':                 # A = (x, y)
            ax, ay = var(t[0])
            x, y = map(int, t[3].split(','))
            s.add(ax == x, ay == y)
        elif t[2] == 'between':          # 2Z = A + B
            (zx, zy), (ax, ay), (bx, by) = var(t[0]), var(t[3]), var(t[5])
            s.add(2 * zx == ax + bx, 2 * zy == ay + by)
        else:                            # Y = X + (dx, dy)
            (yx, yy), (xx, xy) = var(t[0]), var(t[4])
            dx, dy = map(int, t[2].split(','))
            s.add(yx == xx + dx, yy == xy + dy)

    x, y = var('X')
    assert s.check() == sat
    m = s.model()
    ans = m[x].as_fraction(), m[y].as_fraction()

    # z3는 해 하나만 준다. X가 다른 값이 될 수 없는지 확인한다.
    s.add(Or(x != ans[0], y != ans[1]))
    assert s.check() == unsat, 'X가 하나로 정해지지 않습니다'

    print(f'{ans[0]},{ans[1]}')

if __name__ == '__main__':
    main()
