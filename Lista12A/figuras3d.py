import math
from abc import ABC, abstractmethod


class Figura3D(ABC):
    @abstractmethod
    def getVolume(self):
        pass


class Esfera(Figura3D):
    def __init__(self, raio):
        super().__init__()
        self.__raio = raio

    def getVolume(self):
        return 4 / 3 * math.pi * self.__raio ** 3

    def __str__(self):
        return f"Esfera - Raio: {self.__raio}"


class Cubo(Figura3D):
    def __init__(self, lado):
        super().__init__()
        self.__lado = lado

    def getVolume(self):
        return self.__lado ** 3

    def __str__(self):
        return f"Cubo - Lado: {self.__lado}"


if __name__ == "__main__":
    try:
        Figura3D()
    except TypeError as e:
        print("Erro esperado:", e)
        print()

    figuras = [Esfera(2), Cubo(3)]

    for f in figuras: 
        print(f)
        print(f"Volume: {f.getVolume():.2f}")
        print()