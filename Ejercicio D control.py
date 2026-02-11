import sys

def main():
    input = sys.stdin.readline

    n = int(input())

    total_recaudado = 0
    ruta_dinero = {}
    placa_dinero = {}
    placa_rutas = {}

    for _ in range(n):
        ruta, placa, monto = input().split()
        monto = int(monto)

        total_recaudado += monto

        if ruta not in ruta_dinero:
            ruta_dinero[ruta] = 0
        ruta_dinero[ruta] += monto

        if placa not in placa_dinero:
            placa_dinero[placa] = 0
        placa_dinero[placa] += monto

        if placa not in placa_rutas:
            placa_rutas[placa] = set()
        placa_rutas[placa].add(ruta)

    ruta_max = None
    max_dinero = -1
    for ruta, dinero in ruta_dinero.items():
        if dinero > max_dinero:
            max_dinero = dinero
            ruta_max = ruta

    vehiculos_multiruta = 0
    for rutas in placa_rutas.values():
        if len(rutas) > 1:
            vehiculos_multiruta += 1

    placa_max = None
    max_pago = -1
    for placa, dinero in placa_dinero.items():
        if dinero > max_pago:
            max_pago = dinero
            placa_max = placa

    print(total_recaudado)
    print(ruta_max)
    print(vehiculos_multiruta)
    print(placa_max)


if __name__ == "__main__":
    main()
