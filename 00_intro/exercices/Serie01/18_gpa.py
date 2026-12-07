def main():

    notes = {}
    matieres = []
    matiere = ""
    while (matiere != "stop"):
        matiere = input("Intitulé du cours: ")
        if matiere.lower() != "stop":
            matieres.append(matiere)

    print(matieres)

    notes = {}
    for matiere in matieres:
        
            
            notes[matiere] = input(f"Quel est a note pour la matière {matiere}? ")
            while notes[matiere].isdigit():

                              
                print("Ceci n'est pas une note valide")
                notes[matiere] = int(input(f"Quel est a note pour la matière {matiere}? "))

                
                

    print(notes)    
    

if __name__ == "__main__":
    main()