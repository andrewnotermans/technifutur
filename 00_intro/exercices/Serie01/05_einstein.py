def main():
    mass = input("quelle est la masse de l'objet? ")
    energy(mass)

def energy(m):
    C = 3000
    return float((f"E = {m * (C ** 2)}"))

if __name__ == "__main__":
    main()