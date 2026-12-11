import operator
import sys

START = 2026
COMPARE = {'<': operator.lt, '>': operator.gt}

def parse(line):
    """한 줄을 (op, x, cond)로 파싱한다.

    op는 '+'(acc = acc + X) 또는 '-'(acc = X - acc),
    cond는 조건이 없으면 None, 있으면 (비교 연산자, Y)이다.
    """
    instr, _, cond = line.partition(' if ')
    _, _, lhs, op, rhs = instr.split()  # acc = <lhs> <op> <rhs>
    if op == '+':
        inst = ('+', int(rhs))
    else:
        inst = ('-', int(lhs))
    if cond:
        _, cmp, y = cond.split()  # acc <cmp> Y
        return (*inst, (COMPARE[cmp], int(y)))
    return (*inst, None)

def step(acc, inst):
    """명령 하나를 실행한다. 조건이 거짓이면 acc를 그대로 둔다."""
    op, x, cond = inst
    if cond and not cond[0](acc, cond[1]):
        return acc
    return acc + x if op == '+' else x - acc

def main():
    with open(sys.argv[1]) as f:
        program = [parse(line) for line in f.read().strip().splitlines()]

    acc = START
    for inst in program:
        acc = step(acc, inst)
    print(acc)

if __name__ == '__main__':
    main()
