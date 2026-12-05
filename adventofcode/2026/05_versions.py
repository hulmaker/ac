from itertools import product, chain


def factory(s: str):
    f = lambda x: x * 10 + int(s)
    if s == "oct": f = lambda x: int(oct(x)[2:])
    elif s == "bksp": f = lambda x: x // 10
    elif "->" in s: f = lambda x: int(str(x).replace(*s.split("->")))
    elif s[0] == "*": f = lambda x: x * int(s[1:])
    elif s[0] == "/": f = lambda x: x // int(s[1:])
    return lambda x: y if len(str(y := f(x))) <= 4 else x


def bfs_v0(begin: int, buttons: list[str]):
    seen = {begin}
    q = {begin}
    while q:
        num = q.pop()
        for btn in buttons:
            res = op(num, btn)
            if len(str(res)) > 4:
               continue
            if res not in seen:
                q.add(res)
                seen.add(res)
    return seen


def bfs_v1(q: list[set[int]], limit: int, ops: list):
    """
    q[i] jsou navstivena cisla v kroku i
    vkladame do nej vsechny kombinace operaci a cisel z q[-1]
    vsechna navstivena cisla ziskame sjednocenim cisel ze vsech kol
    """
    while q[-1] and len(q) != limit + 1:
        q.append({op(x) for (op, x) in product(ops, q[-1])} - set(chain.from_iterable(q)))
    return sum(set(chain.from_iterable(q)))


def bfs_v2(ops: list, limit: int, q: set[int], seen: set[int], step: int = 0):
    """
    Neni nutne drzet celou historii, staci jen posledni navstivene a celkove navstivene
    To nam dovoli zbavit se dlouheho append a indexovani
    """
    if q and step != limit:
        return bfs_v2(ops, limit, qq := {op(x) for (op, x) in product(ops, q)} - seen, qq | seen, step+1)
    return sum(seen)


def bfs_v3(ops: list, limit: int, seen: set[int], i: int = 0):
    """
    Neni potreba drzet 2 kolekce, staci info o cislu iterace.
    Pokazde expandujeme vsechna cisla znova, pokud reached == seen, tak jsme nenasli nic noveho
    """
    reached = {op(x) for op in ops for x in seen}
    if reached == seen or i == limit:
        return sum(seen)
    return bfs_v3(ops, limit, reached | seen, i+1)


def bfs_v4(ops: list, seen: set[int], k: int = -1):
    """
    Nemusime mit limit a i, staci odecitat od k.
    bool(k) == False prave kdyz k je 0, takze k=-1 iteruje navzdy.
    """
    reached = {op(x) for op in ops for x in seen} | seen
    if reached != seen and k:
        return bfs_v4(ops, reached, k-1)
    return sum(seen)


operators = [factory(s[1:-1]) for s in set(input("Enter instructions:\n").strip().split(" "))]
O = operators

# Tohle je v4 hozena na jeden radek
b5 = lambda s, k: b5(r | s, k-1) if k and (r := {o(x) for o in O for x in s}) != s else sum(s)
# Muzeme se zbavit "!=" kdyz pouzijeme ">" na union
b6 = lambda k, s: b6(k-1, r) if k and (r := {o(x) for o in O for x in s} | s) > s else sum(s)
# Ted se zbavit ternarniho operatoru (tohle uz bolelo :D bohuzel to usetrilo jen 1 char...)
b7 = lambda k, s: k and (r := {o(x) for o in O for x in s} | s) > s and b7(k-1, r) or sum(s)
# Mazu whitespaces a kaslu na to xD
b8=lambda k,s:k and(r:={o(x)for o in O for x in s}|s)>s and b8(k-1,r)or sum(s)
# Solver na Q2 je vlastne kratsi. Beru verzi 8 a mazu limit k
b9=lambda s:(r:={o(x)for o in O for x in s}|s)>s and b(r)or sum(s)
# Ted mi doslo ze ani Q1 nepotrebujeme limit k
# Kdyz definuju expanzi jako "e", tak muzu dostat odpoved na Q1 aplikaci 3x expanze i bez limitu k
e=lambda s:{o(x)for o in O for x in s}|s
b=lambda s:(r:=e(s))>s and b(r)or sum(s)
print("Q1:", sum(e(e(e({0})))), "Q2:", b({0}))


print("-"*100)


print("Q1:", bfs_v1([{0}], 3, operators), "Q2:", bfs_v1([{0}], -1, operators))
print("Q1:", bfs_v2(operators, 3, {0}, {0}), "Q2:", bfs_v2(operators, -1, {0}, {0}))
print("Q1:", bfs_v3(operators, 3, {0}), "Q2:", bfs_v3(operators, -1, {0}))
print("Q1:", bfs_v4(operators, {0}, 3), "Q2:", bfs_v4(operators, {0}, -1))
print("Q1:", b5({0}, 3), "Q2:", b5({0}, -1))
print("Q1:", b6(3, {0}), "Q2:", b6(-1, {0}))
print("Q1:", b7(3, {0}), "Q2:", b7(-1, {0}))
print("Q1:", b8(3, {0}), "Q2:", b8(-1, {0}))
print("Q1:", sum(e(e(e({0})))), "Q2:", b({0}))
