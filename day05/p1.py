import sys

def parse_button(token):
    # '[*7]' → '*7'처럼 대괄호를 벗기고 종류별로 함수를 만든다.
    # 함수 안에서 만들어 반환해야 a, b 값이 버튼마다 따로 고정된다.
    t = token.strip('[]')
    if t == 'oct':
        return lambda x: int(oct(x)[2:])
    if t == 'bksp':
        return lambda x: x // 10
    if t.startswith('*'):
        a = int(t[1:])
        return lambda x: x * a
    if t.startswith('/'):
        a = int(t[1:])
        return lambda x: x // a
    if '->' in t:
        a, b = t.split('->')
        return lambda x: int(str(x).replace(a, b))
    # 숫자 버튼: 뒤에 이어 붙이되, 0이면 대체한다.
    return lambda x: int(str(x) + t) if x else int(t)

def main():
    with open(sys.argv[1]) as f:
        data = f.read().strip().splitlines()

    buttons = [parse_button(token) for token in data[0].split()]

    # 누름 횟수별로 한 레벨씩 펼친다. level은 정확히 k번 눌러 도달한 값들,
    # reachables는 k번 이하로 도달한 값들이다.
    level = {0}
    reachables = {0}
    for _ in range(3):
        level = {b(x) for x in level for b in buttons}
        reachables |= level

    print(sum(reachables))

if __name__ == '__main__':
    main()
