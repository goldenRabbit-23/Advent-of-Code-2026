import sys
from collections import Counter
from math import prod

def main():
    with open(sys.argv[1]) as f:
        data = [int(line) for line in f.read().split()]

    # 가장 적게 등장한 숫자 3개의 곱
    bottom3 = [n for n, _ in Counter(data).most_common()[-3:]]
    print(prod(bottom3))

if __name__ == '__main__':
    main()
