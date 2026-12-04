def set_age(age):
    if age < 0:
        raise ValueError("AGE DOIT ETRE POSITIF")
    return age


def main():
    while True:
        try:
            x = int(input("Quel est ton âge ? "))
            x = set_age(x)
        except ValueError:
            print("L'âge doit être un entier.")      
        except TypeError:
            set_age(x);

        else:
            print(f"Tu as {x} ans.")
            break
    print("Fin de saisie")


if __name__ == "__main__":
    main()