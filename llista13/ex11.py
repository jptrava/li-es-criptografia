P_MOD = 17
A_CURVA = 2
B_CURVA = 2


def na_curva(ponto):
    if ponto is None:
        return True
    x, y = ponto
    return (y*y - (x*x*x + A_CURVA*x + B_CURVA)) % P_MOD == 0


def inverso(x):
    return pow(x % P_MOD, -1, P_MOD)


def somar(ponto_p, ponto_q):
    if ponto_p is None:
        return ponto_q
    if ponto_q is None:
        return ponto_p
    xp, yp = ponto_p
    xq, yq = ponto_q
    if xp == xq and (yp + yq) % P_MOD == 0:
        return None
    # TODO 1: escolha da formula de lambda
    if ponto_p == ponto_q:
        lam = (3*xp*xp + A_CURVA) * inverso(2*yp) % P_MOD   # duplicacao
    else:
        lam = (yq - yp) * inverso(xq - xp) % P_MOD          # soma comum
    # TODO 2: coordenadas do resultado
    xr = (lam*lam - xp - xq) % P_MOD
    yr = (lam*(xp - xr) - yp) % P_MOD
    return (xr, yr)


def multiplicar(k, ponto):
    if k < 0:
        raise ValueError("Use k inteiro e nao negativo")
    resultado = None
    atual = ponto
    # TODO 3: duplicar e somar
    while k > 0:
        if k % 2 == 1:
            resultado = somar(resultado, atual)
        atual = somar(atual, atual)
        k = k // 2
    return resultado


G = (5, 1)
print("G pertence?", na_curva(G))
print("Inverso de 2:", inverso(2))

# Testes basicos
assert somar(G, None) == G
assert somar(G, (5, 16)) is None
assert somar(G, G) == (6, 3)
assert somar(G, (6, 3)) == (10, 6)
assert multiplicar(5, G) == (9, 16)

# Tarefa 2
assert multiplicar(0, G) is None
assert multiplicar(1, G) == G
assert multiplicar(19, G) is None
assert multiplicar(20, G) == G

# Tarefa 3: lista de multiplos
for k in range(1, 20):
    m = multiplicar(k, G)
    assert na_curva(m)
    if k < 19:
        assert m is not None
    print(f"{k}G =", m)

# Tarefa 4: acordo de chaves (Exemplo 6 e variacao 1..18)
A, B = multiplicar(2, G), multiplicar(3, G)
assert multiplicar(2, B) == multiplicar(3, A) == (16, 13)
for sa in range(1, 19):
    for sb in range(1, 19):
        assert multiplicar(sa, multiplicar(sb, G)) == multiplicar(sb, multiplicar(sa, G))
print("Acordo confere para todos os privados de 1 a 18")

# Tarefa 5: ataque por enumeracao
def quebrar(publico):
    for k in range(1, 19):
        if multiplicar(k, G) == publico:
            return k

print("Privado de B =", quebrar(B))
print("Segredo de Alice a partir so dos publicos:", multiplicar(quebrar(B), A))

# Questao 7
print("(10,2) na curva?", na_curva((10, 2)))
print("(0,6) na curva?", na_curva((0, 6)), "| (1,1) na curva?", na_curva((1, 1)))
