class Frete:
    def __init__(self, d, p):
        self.__distancia = d  
        self.__peso = p       

    def valorFrete(self):
        return self.__distancia * self.__peso * 0.01

    def __str__(self):
        return f"Distância: {self.__distancia} Km - Peso: {self.__peso} Kg"


class FreteExpresso(Frete):
    def __init__(self, d, p, s):
        super().__init__(d, p)
        self.__seguro = s 

    def valorFrete(self):
        return 2 * super().valorFrete() + 0.01 * self.__seguro

    def __str__(self):
        return super().__str__() + f" - Seguro: R$ {self.__seguro:.2f}"


if __name__ == "__main__":
    fretes = [Frete(500, 20), FreteExpresso(500, 20, 1000)]

    for f in fretes:
        print(f)
        print(f"Valor do frete: R$ {f.valorFrete():.2f}")
        print()