class Vault:
    def __init__(self, galleons=0, sickles=0, knuts=0):
        self.galleons, self.sickles, self.knuts = galleons, sickles, knuts

    def __add__(self, other):
        
        return Vault(
            self.galleons + other.galleons,
            self.sickles + other.sickles,
            self.knuts + other.knuts
        )
 # ajouter __str__ pour afficher total
    def __str__(self):
        return f"{self.galleons} galleons, {self.sickles} sickles, {self.knuts} knuts"

potter = Vault(10, 5, 2)
weasley = Vault(5, 10, 15)
total = potter + weasley

print(total)