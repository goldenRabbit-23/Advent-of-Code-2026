import sys

TARGET = 2026
INF = float('inf')
ALL = (-INF, INF)

def parse(line):
    """한 줄을 (op, x, 참 구간, 거짓 구간)으로 파싱한다.

    op는 '+'(acc = acc + X) 또는 '-'(acc = X - acc)이다.
    구간은 조건이 참/거짓이 되는 acc의 닫힌 구간이며, 조건이 없으면 참 구간은 전체, 거짓 구간은 None이다.
    """
    instr, _, cond = line.partition(' if ')
    _, _, lhs, op, rhs = instr.split()  # acc = <lhs> <op> <rhs>
    x = int(rhs) if op == '+' else int(lhs)
    if not cond:
        return op, x, ALL, None
    _, cmp, y = cond.split()  # acc <cmp> Y
    y = int(y)
    if cmp == '<':
        return op, x, (-INF, y - 1), (y, INF)
    return op, x, (y + 1, INF), (-INF, y)

def intersect(a, b):
    lo, hi = max(a[0], b[0]), min(a[1], b[1])
    return (lo, hi) if lo <= hi else None

def merge(intervals):
    """겹치거나 맞닿은 구간을 합친다."""
    merged = []
    for lo, hi in sorted(intervals):
        if merged and lo <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
        else:
            merged.append((lo, hi))
    return merged

def preimage(intervals, inst):
    """명령 실행 후 acc가 intervals 안에 들어가게 하는 실행 전 acc의 집합.

    조건이 참이면 변환 결과가, 거짓이면 acc 자신이 intervals 안에 있어야 한다.
    """
    op, x, true_part, false_part = inst
    result = []
    for lo, hi in intervals:
        # acc + x ∈ [lo, hi] ⇔ acc ∈ [lo - x, hi - x]
        # x - acc ∈ [lo, hi] ⇔ acc ∈ [x - hi, x - lo]
        inv = (lo - x, hi - x) if op == '+' else (x - hi, x - lo)
        result.append(intersect(inv, true_part))
        if false_part:
            result.append(intersect((lo, hi), false_part))
    return merge(r for r in result if r)

def main():
    with open(sys.argv[1]) as f:
        program = [parse(line) for line in f.read().strip().splitlines()]

    # 출력 {TARGET}에서 시작해 명령을 거꾸로 거슬러 올라간다.
    intervals = [(TARGET, TARGET)]
    for inst in reversed(program):
        intervals = preimage(intervals, inst)

    print(sum(hi - lo + 1 for lo, hi in intervals))

if __name__ == '__main__':
    main()
