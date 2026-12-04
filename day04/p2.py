import sys

def min_period(barcode):
    # 길이 p의 명령어는 i % p가 같은 위치들에 같은 색을 찍는다.
    # 각 그룹에서 '?'를 뺀 알려진 색이 하나 이하이면 p로 출력할 수 있다.
    for p in range(1, len(barcode) + 1):
        if all(len(set(barcode[r::p]) - {'?'}) <= 1 for r in range(p)):
            return p

def main():
    with open(sys.argv[1]) as f:
        data = f.read().strip().splitlines()

    # 모든 줄을 이어 붙인 하나의 긴 바코드에 대해 같은 문제를 푼다.
    print(min_period(''.join(data)))

if __name__ == '__main__':
    main()
