from collections import deque
import sys

def main():
    input = sys.stdin.readline

    N = int(input())

    cola_V = deque()
    cola_J = deque()
    cola_C = deque()
    cola_S = deque()

    llegadas = []
    for _ in range(N):
        t, tipo = input().split()
        llegadas.append((int(t), tipo))

    tiempo = 0
    idx = 0

    caja1_libre = 0
    caja2_libre = 0

    while True:
        while idx < N and llegadas[idx][0] == tiempo:
            _, tipo = llegadas[idx]
            if tipo == 'V':
                cola_V.append(tiempo)
            elif tipo == 'J':
                cola_J.append(tiempo)
            elif tipo == 'C':
                cola_C.append(tiempo)
            else:
                cola_S.append(tiempo)
            idx += 1

        if tiempo >= caja1_libre:
            if cola_V:
                cola_V.popleft()
                caja1_libre = tiempo + 5
            elif cola_J:
                cola_J.popleft()
                caja1_libre = tiempo + 5
            elif cola_C:
                cola_C.popleft()
                caja1_libre = tiempo + 5
            elif cola_S:
                if tiempo - cola_S[0] > 10:
                    cola_S.popleft()
                    caja1_libre = tiempo + 5

        if tiempo >= caja2_libre and cola_S:
            cola_S.popleft()
            caja2_libre = tiempo + 2

        if (
            idx == N and
            not cola_V and not cola_J and not cola_C and not cola_S and
            tiempo >= caja1_libre and tiempo >= caja2_libre
        ):
            print(tiempo)
            return

        tiempo += 1


if __name__ == "__main__":
    main()
