def main():
    characters = [
    {"name": "Hermione", "house": "Gryffindor", "patronus": "Otter"},
    {"name": "Harry", "house": "Gryffindor", "patronus": "Stag"},
    {"name": "Draco", "house": "Slytherin", "patronus": None},
    {"name": "Ron", "house": "Gryffindor", "patronus": "Jack Russell Terrier"},
    {"name": "Ginny", "house": "Gryffindor", "patronus": "Horse"},
    {"name": "Luna", "house": "Ravenclaw", "patronus": "Hare"},
    {"name": "Neville", "house": "Gryffindor", "patronus": None},
    {"name": "Seamus", "house": "Gryffindor", "patronus": "Fox"},
    {"name": "Cho", "house": "Ravenclaw", "patronus": "Swan"},
    {"name": "Ernie", "house": "Hufflepuff", "patronus": "Boar"},
    {"name": "Cedric", "house": "Hufflepuff", "patronus": None},
    {"name": "Lily", "house": "Gryffindor", "patronus": "Doe"},
    {"name": "James", "house": "Gryffindor", "patronus": "Stag"},
    {"name": "Sirius", "house": "Gryffindor", "patronus": None},
    {"name": "Remus", "house": "Gryffindor", "patronus": "Wolf"},
    {"name": "Tonks", "house": "Hufflepuff", "patronus": "Wolf"},
    {"name": "Arthur", "house": "Gryffindor", "patronus": "Weasel"},
    {"name": "Severus", "house": "Slytherin", "patronus": "Doe"},
    {"name": "Minerva", "house": "Gryffindor", "patronus": "Cat"},
    {"name": "Albus", "house": "Gryffindor", "patronus": "Phoenix"},
    {"name": "Dolores", "house": "Slytherin", "patronus": "Cat"},
    {"name": "Lucius", "house": "Slytherin", "patronus": None},
    {"name": "Bellatrix", "house": "Slytherin", "patronus": None},
    ]

    house = input("Votre nom de maison : ").strip().lower()
    result = []
    for character in characters:
        if character["house"].lower() == house:
            result.append({"name": character["name"], "patronus": character["patronus"] or "Aucun Patronus"})

    for r in result:
        print(f"{r['name']} : {r['patronus']}")
        


 

if __name__ == "__main__":
    main()