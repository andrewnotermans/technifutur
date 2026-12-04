import sys

def main():

    if len(sys.argv) < 2:
        sys.exit("Too few arguments")

    names = sys.argv[1:]
    for name in names:
        print(f"Votre nom est {name}")
    
    print(names)



if __name__ == "__main__":
    main()