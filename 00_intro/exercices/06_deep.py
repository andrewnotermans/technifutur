def main():
    reponse = input("quel est votre nombre? ")
    try:
        int_reponse = int(reponse)
    
        if(int_reponse == 42):
            
            print('Oui')
        else:
            print("Non")
    except  ValueError:
        if(" ".join((reponse.lower().replace("-", " ").split())) == 'quarante deux'):
            print("Oui")
        else :
            print("Non")


if __name__ == "__main__":
    main()