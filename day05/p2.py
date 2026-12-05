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

    # 화면은 네 자리까지라 값은 0~9999 중 하나뿐이다. 다섯 자리가 되는
    # 버튼은 아무 일도 하지 않으므로(제자리) 결과에서 빼도 된다.
    # level에는 이번에 처음 도달한 값만 남기고, 새 값이 없으면 멈춘다.
    level = {0}
    reachables = {0}
    while level:
        level = {y for x in level for b in buttons if (y := b(x)) < 10000}
        level -= reachables
        reachables |= level

    print(sum(reachables))

if __name__ == '__main__':
    main()
