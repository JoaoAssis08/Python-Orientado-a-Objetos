import random
from rich import print
from abc import ABC, abstractmethod


class Personagem(ABC):

    def __init__(self, nome, vida):

        self.nome = nome

        self.vida = vida

        self.golpes = []


    def atacar(self, alvo, forca = 50):
        if self.vida > 0 and alvo.vida > 0:
            golpe = self.golpes[random.randrange(0, len(self.golpes))]
            print(f"[green]{self.nome}({self.vida})[/] atacou [red]{alvo.nome}({alvo.vida})[/] com um [blue]{golpe}[/] de força {forca}")
            alvo.receber_dano(forca)
        else:
                print(f"O ataque {self.nome} -> {alvo.nome} não pode acontecer")


    def receber_dano(self, dano):
        fator = random.randint(0, dano)
        self.vida -= fator
        if self.vida < 0 :
            self.vida = 0
        print(f'O [blue]{self.nome}[/] recebeu dano de [red]{fator}![/] e ficou com [green]{self.vida} de vida[/]')


    @abstractmethod
    def curar(self):
        pass



class Guerreiro(Personagem):
    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ["Soco", "Golpe de Machado", "Pulo Giratório"]


    def curar(self):
        fator = random.randint(0, 100)
        self.vida += fator
        print(f"[blue]{self.nome}[/] se curou [green]{fator}[/] pontos de vida e ficou com {self.vida} de vida")


class Mago(Personagem):
    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ["Bola de Fogo", "Raio Congelante", "Magia Estática"]
        

    def curar(self):
        pass