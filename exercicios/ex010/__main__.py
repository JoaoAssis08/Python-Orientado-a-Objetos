from ex010 import *
from rich import inspect

def main():
    av1 = Avaliacao('Pedro', 'Matemática')
    av1.nota = -3.5
    print(f"{av1.nome} tirou {av1.nota} em {av1.diciplina}")
    inspect(av1, private=True)

if __name__ == '__main__':
    main()