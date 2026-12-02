from rich import inspect, print
from personagem_rpg import *

def main():
    p1 = Guerreiro("Pikachu", 100)
    p2 = Mago("Gandalf", 200)

    p1.atacar(p2, 100)
    p2.atacar(p1)
    p1.curar()

if __name__ == "__main__":
    main()
