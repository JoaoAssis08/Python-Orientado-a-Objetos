from classes import Quadrado, Circulo

def main():
    p1= Quadrado(12)
    print(f"{type(p1).__name__}:")
    print(f"Perímetro = {p1.perimetro():.1f}")
    print(f"Area = {p1.area():.1f}\n")

    p2 = Circulo(5)
    print(f"{type(p2).__name__}:")
    print(f"Perímetro = {p2.perimetro():.1f}")
    print(f"Area = {p2.area():.1f}")

if __name__ == "__main__":
    main()