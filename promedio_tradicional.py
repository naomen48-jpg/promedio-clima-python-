def ingresar_temperaturas():
    print("PROMEDIO SEMANAL - TRADICIONAL")
    temperaturas = []

    for i in range(1, 8):
        temp = float(input(f"Temperatura día {i}: "))
        temperaturas.append(temp)

    return temperaturas


def calcular_promedio(temperaturas):
    return sum(temperaturas) / len(temperaturas)


def main():
    temps = ingresar_temperaturas()
    promedio = calcular_promedio(temps)
    print(f"\nEl promedio semanal es: {promedio:.2f} °C")


if __name__ == "__main__":
    main()

