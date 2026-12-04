import random

def main():

    coin = random.choice(["heads", "tails"])
    number = random.randint(1, 10)
    print(coin, number)


if __name__ == "__main__":
    main()