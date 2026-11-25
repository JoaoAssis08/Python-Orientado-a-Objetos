from abc import ABC, abstractmethod

class Personagem(self, nome, vida):
    self.nome = nome
    self.vida = vida
    self.golpes

    def atacar(self, alvo, forca):
        self.alvo = alvo
        self.forca = forca

    def receber_dano(self, dano):
        pass

    @abstractmethod
    def curar(self):
        pass
