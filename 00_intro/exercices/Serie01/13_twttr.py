def main():
    voyelles = ["a", "e", "i", "o", "u"]
    text = input("Votre message : ")
    newtext = ""
    for char in text:
        if char.lower() not in voyelles:
             newtext += char

    print(newtext)     

    


if __name__ == "__main__":
        main()