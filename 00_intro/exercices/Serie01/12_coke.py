def main():
    solde = 50
    coin = int(input("Prix : 0.50€, veuillez payer avec de  pièces de 50, 25, 10 et 5 centimes :"))
    while solde > 0:
        
        while coin != 50 and coin != 25 and coin != 10 and coin != 5:
            print("Monnaie rejetée ")
            coin = int(input("veuillez payer avec de  pièces de 50, 25, 10 et 5 centimes "))
        
        solde -= coin
        if (solde > 0):
            coin = int(input(f"reste à payer {solde}, veuillez payer avec de  pièces de 50, 25, 10 et 5 centimes"))
        else:
            print(f"montant à rendre {solde}, enjoy your coffee")
        

 
if __name__ == "__main__":
    main()