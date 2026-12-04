def add_item(item, box=[]):
    box.append(item)
    return box


def main():

    print(add_item("pomme"))
    print(add_item("poire"))

if __name__ == "__main__":
    main()