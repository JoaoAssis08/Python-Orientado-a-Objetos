class Avaliacao:

    def __init__(self, nome: str, diciplina: str, nota: float = 0) -> str:
        self.nome = nome
        self.diciplina = diciplina
        self._nota = nota

    #Criando Atributo Validavel
    @property
    def nota(self): #getter
        return self._nota

    @nota.setter
    def nota(self, valor): #setter
        if 0 <= valor <= 10:
            self._nota = valor
        else:
            print('Nota invalida!')
