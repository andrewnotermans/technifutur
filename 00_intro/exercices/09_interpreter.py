def main():
    input_user = input("Taper 'x y z' séparée par des espaces où x et z sont des entiers et y est un opérateur parmi + , -, *, /. :")
    input_clean = input_user.split()

    if(len(input_clean) > 3):
        print("Erreur : l'input n'est pas valide.")
    try:
        z = float(input_clean[2])
        x = float(input_clean[0])
        y = input_clean[1]
        match y:
            case "+":
                print(f"{x} + {z} = {(x + z):.2f}")
            case "-":
                print(f"{x} - {z} = {(x - z):.2f}")
            case "*":
                print(f"{x} * {z} = {(x * z):.2f}")
            case "/":
                print(f"{x} * {z} = {(x / z):.2f}")
    except:
        print("Erreur : l'input n'est pas valide.")
                                
if __name__ == "__main__":
    main()