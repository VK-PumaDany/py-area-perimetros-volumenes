PI = 3.1416  # math.pi


class CalcularPerimetro:
    def __init__(self, medida: str = "cm"):
        self.medida = medida

    def cuadrado(self, valor: int):
        print("Perímetro del cuadrado: ", valor * valor, self.medida)

    def reactangulo(self, valor_lado_a, valor_lado_b):
        lado_a = valor_lado_a + valor_lado_a
        lado_b = valor_lado_b + valor_lado_b
        print("Perímetro del rectangulo: ", lado_a + lado_b, self.medida)

    def triangulo(self, valor_lado_a, valor_lado_b, valor_lado_c):
        print(
            "Perímetro del triangulo: ",
            valor_lado_a + valor_lado_b + valor_lado_c,
            self.medida,
        )

    def circulo(self, valor_radio):
        print("Perímetro del circulo: ", (2 * PI) * valor_radio, self.medida)

    def n_lados(self):
        num_lados = int(input("Escriba el número de lados de la figura: "))
        if num_lados <= 2:
            print(
                "No existe ninguna figura geométrica que tenga dos lados y no cuetes con el dígono"
            )
            return
        acu = 0
        for i in range(num_lados):
            medida_de_cada_lado = int(input(f"Medida del lado {i + 1}: "))
            acu = acu + medida_de_cada_lado
        print("El perimetro de su figura es: ", acu, self.medida)


class CalcularAreas:
    def __init__(self, medida: str = "cm²"):
        self.medida = medida

    def cuadrado(self, valor: int):
        print(
            "Área del cuadrado: ",
            valor * valor,
            self.medida,
        )

    def reactangulo(self, valor_lado_a, valor_lado_b):
        print("Área del rectangulo: ", valor_lado_a * valor_lado_b, self.medida)

    def triangulo(self, base, altura):
        print("Área del triángulo: ", (base * altura) / 2, self.medida)

    def circulo(self, radio):
        print("Área de un circulo: ", PI * (radio**2), self.medida)

    def rombo(self, diagonal_mayor, diagonal_menor):
        print("Área rombo: ", (diagonal_mayor * diagonal_menor) / 2, self.medida)

    def segun_su_apotema_y_lados(self, lados, apotema):
        print("Área: ", (lados * apotema) / 2, self.medida)
        return (lados * apotema) / 2

    def trapecio(self, base_mayor, base_menor, altura):
        print(
            "Área de un trapecio: ",
            ((base_mayor + base_menor) / 2) * altura,
            self.medida,
        )


areas = CalcularAreas()


class CalcularVolumenes:
    def __init__(self, medida: str = "cm³"):
        self.medida = medida

    def cubo(self, area: int):
        print(
            "Volumen del cubo: ",
            area**3,
            self.medida,
        )

    def esfera(self, radio):
        print(
            "Volumen de la esfera: ",
            (4 / 3) * (PI * (radio**3)),
            self.medida,
        )

    def cono(self, radio, altura):
        print(
            "Volumen del cono: ",
            (1 / 3) * (PI * (radio**2) * altura),
            self.medida,
        )

    def piramide(self, apotema, altura):
        print(
            "Volumen del pirámide: ",
            (1 / 3) * ((apotema**2) * altura),
            self.medida,
        )

    def cilindro(self, radio, altura):
        print(
            "Área cilindro: ",
            (PI * (radio**2) * altura),
            self.medida,
        )

    def paralelepido(
        self,
        lados,
        apotema,
        altura,
    ):
        areaParelelepido = areas.segun_su_apotema_y_lados(lados, apotema)
        print(
            "Área paralelepido: ",
            (areaParelelepido * altura),
            self.medida,
        )
        print("\n")
