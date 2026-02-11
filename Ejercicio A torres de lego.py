import sys

def main():
    data = sys.stdin.read().strip().split()
    
    N = int(data[0])
    E = int(data[1])

    H = list(map(int, data[2:]))

    energia = E
    altura = H[0]

    for i in range(1, N):
        if H[i] > altura:
            energia -= (H[i] - altura)
            if energia < 0:
                sys.stdout.write("Invalida")
                return
        else:
            altura = H[i]

    sys.stdout.write("Valida")


if __name__ == "__main__":
    main()
