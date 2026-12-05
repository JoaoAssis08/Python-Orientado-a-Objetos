class Avaliacao:

    def __init__(self, nome: str, diciplina: str, nota: float) -> str:
        self.nome = nome
        self.diciplina = diciplina
        self._nota = nota

# Métodos Acessores
    def get_nota(self): # Método Getter
        return self._nota

    def set_nota(self, valor): # Método Setter
        if 0 <= valor <= 10:
            self._nota = valor
        else:
            print('Nota invalida!')