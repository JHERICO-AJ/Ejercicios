import sys

def es_primo(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def main():
    input = sys.stdin.readline

    N = int(input())

    mejor_racha = 0
    mejor_posicion = -1

    for i in range(N):
        valores = list(map(int, input().split()))

        racha_actual = 0
        max_racha = 0

        for v in valores:
            if es_primo(v):
                racha_actual += 1
                if racha_actual > max_racha:
                    max_racha = racha_actual
            else:
                racha_actual = 0

        if max_racha >= mejor_racha:
            mejor_racha = max_racha
            mejor_posicion = i + 1  

    if mejor_racha == 0:
        print("pipipi")
    else:
        print(f"p{mejor_posicion}")


if __name__ == "__main__":
    main()
