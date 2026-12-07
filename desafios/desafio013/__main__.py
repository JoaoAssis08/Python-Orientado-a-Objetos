from classes013 import Termostato
from rich import print, inspect

def main():
    t = Termostato()
    t.temperatura = 20.5
    inspect(t, private=True)
    print(f"A temperatura atual é de {t.ftemperatura}")

if __name__ == '__main__':
    main()