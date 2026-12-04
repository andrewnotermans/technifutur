# def main():
#     name = input("What's your name? ")
#     hello(name)
#     hello()

# def hello(to="world"):
#     print(f"hello, {to}")


def main():
    z = int(input("type your number: "))
    n = int(input("What's the exponent? "))
    print(f"the power {n} of {z} is {square(z, n)}")     

def square(a, b):
    return a ** b

if __name__ == "__main__":
    main()