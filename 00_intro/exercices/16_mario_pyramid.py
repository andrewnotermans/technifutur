def main():
    while True:
        saisie = input("Saisir une haiteur entre 1 et 8 : ")
        if saisie.isdigit():
            height = int(saisie)
            if 1 <= height <= 8:
                break
        print("Entrée invalide, entrez un entier entre 1 et 8.")
        
    print_square(height)

# grid.py
def print_square(size):
    for i in range(size):
        print(" " * (size - i - 1) + "#" * (i + 1))



if __name__ == "__main__":
    main()