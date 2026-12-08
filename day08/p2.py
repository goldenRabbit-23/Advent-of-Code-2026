import sys
from math import isqrt

OFFSET = 100000000000000

def char_at(seed, p):
    """확장된 문자열의 p번째(0-based) 글자를 문자열을 만들지 않고 구한다."""
    L = len(seed)
    # seed 뒤의 글자는 모두 앞쪽 글자의 복사본이므로 seed에 닿을 때까지 거슬러 간다.
    while p >= L:
        # N단계 블록은 S_N = L + N(N-1)/2에서 시작한다. S_N <= p인 가장 큰 N을 구한다.
        N = (1 + isqrt(8 * (p - L) + 1)) // 2
        k = p - (L + N * (N - 1) // 2)
        # 블록은 [N-1, 2N-2]를 뒤집은 것이므로 오프셋 k의 원본은 2N-2-k이다.
        p = 2 * N - 2 - k
    return seed[p]

def main():
    with open(sys.argv[1]) as f:
        data = f.read().strip().splitlines()

    seed = data[0].split()[1]
    start = int(data[1].split()[2]) + OFFSET - 1  # 0-based
    length = int(data[2].split()[2])

    print(''.join(char_at(seed, p) for p in range(start, start + length)))

if __name__ == '__main__':
    main()
