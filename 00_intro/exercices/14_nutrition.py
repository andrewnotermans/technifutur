def main():
    fruits = {"fraise" : 55, "avocat" : 154, "banane": 125, "orange": 70}

    choice = input("Votre aliment : ")
    if choice.lower() not in fruits:
        return 0

    print(f"Votre aliment : {choice}. Total calorique: {fruits[choice.lower()]}")

if __name__ == "__main__":
        main()