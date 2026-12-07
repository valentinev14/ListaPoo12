import math

class Retangulo:
    def __init__(self, b, h):
        self.__b = b
        self.__h = h

    def getBase(self):
        return self.__b

    def getAltura(self):
        return self.__h

    def calcArea(self):
        return self.__b * self.__h

    def calcDiagonal(self):
        return math.sqrt(self.__b ** 2 + self.__h ** 2)

    def __str__(self):
        return f"Retângulo - Base: {self.__b} - Altura: {self.__h}"


class Quadrado(Retangulo):
    def __init__(self, l):
        super().__init__(l, l) 
    def __str__(self):
        return f"Quadrado - Lado: {self.getBase()}"


if __name__ == "__main__":
    figuras = [Retangulo(3, 4), Quadrado(5)]

    for f in figuras:
        print(f)
        print(f"Área: {f.calcArea():.2f}")
        print(f"Diagonal: {f.calcDiagonal():.2f}")
        print()