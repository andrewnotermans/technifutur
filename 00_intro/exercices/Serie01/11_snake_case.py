def main():
    name = input("Taper un nom en camelCase: ")
    print(camelcase(name))

def camelcase(name):
    result = ""
    for char in name:
        
        if char.isupper():
            result += "_" + char.lower()
        else:
            result += char

    return result



if __name__ == "__main__":
    main()