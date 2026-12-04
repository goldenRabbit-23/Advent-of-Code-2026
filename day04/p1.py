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

    print(sum(min_period(barcode) for barcode in data))

if __name__ == '__main__':
    main()
