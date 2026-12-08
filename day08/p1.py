import sys

def main():
    with open(sys.argv[1]) as f:
        data = f.read().strip().splitlines()

    s = data[0].split()[1]
    start = int(data[1].split()[2]) - 1  # 0-based
    length = int(data[2].split()[2])

    # N단계: s[N-1 : 2N-1]을 뒤집어 끝에 붙인다.
    N = 1
    while len(s) < start + length:
        s += s[N-1:2*N-1][::-1]
        N += 1

    print(s[start:start + length])

if __name__ == '__main__':
    main()
