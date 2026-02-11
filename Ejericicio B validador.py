import sys
sys.setrecursionlimit(10**7)

def main():
    entrada = sys.stdin.read().split()
    pos = 0

    n = int(entrada[pos]); pos += 1
    q = int(entrada[pos]); pos += 1

    deps = [[] for _ in range(n + 1)]
    respuestas = []

    def recorrer(x, en_camino, usado):
        if en_camino[x]:
            return -1
        if usado[x]:
            return 0

        en_camino[x] = True
        usado[x] = True
        total = 1

        for y in deps[x]:
            r = recorrer(y, en_camino, usado)
            if r == -1:
                return -1
            total += r

        en_camino[x] = False
        return total

    for _ in range(q):
        tipo = entrada[pos]
        pos += 1

        if tipo == 'A':
            a = int(entrada[pos])
            b = int(entrada[pos + 1])
            pos += 2
            deps[a].append(b)

        elif tipo == 'R':
            a = int(entrada[pos])
            b = int(entrada[pos + 1])
            pos += 2
            if b in deps[a]:
                deps[a].remove(b)

        else:  # D
            inicio = int(entrada[pos])
            pos += 1

            usado = [False] * (n + 1)
            en_camino = [False] * (n + 1)

            ans = recorrer(inicio, en_camino, usado)
            if ans == -1:
                respuestas.append("-1")
            else:
                respuestas.append(str(ans))

    print("\n".join(respuestas))

if __name__ == "__main__":
    main()
