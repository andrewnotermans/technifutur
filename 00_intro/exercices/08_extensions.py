def main():
    name = input("nom du fichier: ")

    if(name.endswith(".gif")): print("image/gif")
    elif(name.endswith("jpg") | name.endswith("jpeg")): print("image/jpeg")
    elif(name.endswith("png")): print("image/png")
    elif(name.endswith("pdf")): print("application/pdf")
    elif(name.endswith("txt")): print("text/plain")
    elif(name.endswith("_")): print("application/octet-stream")
    else: print("Not a valid name")


if __name__ == "__main__":
    main()