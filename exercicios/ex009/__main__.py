from ex009 import *
from rich import inspect

def main():
    av1 = Avaliacao('Pedro', 'Matemática', 9.5)
    av1.set_nota(7.2)
    print(f"{av1.nome} tirou {av1.get_nota()} em {av1.diciplina}")
    inspect(av1, private=True)

if __name__ == '__main__':
    main()