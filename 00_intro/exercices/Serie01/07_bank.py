def main():
    salutations = input("")
    if(salutations.lower().startswith('bonjour')):
        print("0€")
    elif(salutations.startswith('b')):
        print("20€")
    else:
        print("100€")


if __name__ == "__main__":
    main()