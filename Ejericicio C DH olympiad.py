def main():
    n = int(input())
    habilidades = list(map(int, input().split()))

    prog = []
    mate = []
    pe = []

    for i in range(n):
        if habilidades[i] == 1:
            prog.append(i + 1)
        elif habilidades[i] == 2:
            mate.append(i + 1)
        else:
            pe.append(i + 1)

    equipos = min(len(prog), len(mate), len(pe))

    if equipos == 0:
        print(0)
        return

    print(equipos)
    for i in range(equipos):
        print(prog[i], mate[i], pe[i])


if __name__ == "__main__":
    main()
