from abc import ABC, abstractmethod

class Funcionario(ABC):
    def __init__(self, nome: str, salario: float):
        self.nome = nome
        self.__salario = salario

    @abstractmethod
    def calcular_bonus():
        pass

class Gerente(Funcionario):
    def __init__(self, nome, salario):
        super().__init__(nome, salario)
        self.nome = nome
        self.__salario = salario

    def calcular_bonus(self):
        bonus = self.__salario * (15 / 100)
        return bonus

    def __str__(self):
        bonus = self.calcular_bonus()

        return f"{self.nome} ganha R${self.__salario:.2f} e por ser {__class__.__name__} o bônus será de R${bonus:.2f}"


class Desingner(Funcionario):
    def __init__(self, nome, salario):
        super().__init__(nome, salario)
        self.nome = nome
        self.__salario = salario

    def calcular_bonus(self):
        bonus = self.__salario * (8 / 100)
        return bonus

    def __str__(self):
        bonus = self.calcular_bonus()

        return f"{self.nome} ganha R${self.__salario:.2f} e por ser {__class__.__name__} o bônus será de R${bonus:.2f}"


class Desenvolvedor(Funcionario):
    def __init__(self, nome, salario):
        super().__init__(nome, salario)
        self.nome = nome
        self.__salario = salario

    def calcular_bonus(self):
        bonus = self.__salario * (10 / 100)
        return bonus

    def __str__(self):
        bonus = self.calcular_bonus()

        return f"{self.nome} ganha R${self.__salario:.2f} e por ser {__class__.__name__} o bônus será de R${bonus:.2f}"