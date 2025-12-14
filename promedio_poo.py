class ClimaSemanal:
    def __init__(self):
        self.temperaturas = []

    def ingresar_datos(self):
        print("PROMEDIO SEMANAL - POO")

        for i in range(1, 8):
            temp = float(input(f"Temperatura día {i}: "))
            self.temperaturas.append(temp)

    def calcular_promedio(self):
        return sum(self.temperaturas) / len(self.temperaturas)


def main():
    clima = ClimaSemanal()
    clima.ingresar_datos()
    promedio = clima.calcular_promedio()
    print(f"\nEl promedio semanal es: {promedio:.2f} °C")


if __name__== "__main__":
    main()
