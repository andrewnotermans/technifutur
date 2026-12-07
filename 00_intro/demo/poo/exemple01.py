class Student:

    school = "Poudlard" # commun à tous

    def __init__(self, name: str, house: str = "Griffindor"):

        
        self._name = name
        self._house = house # propre à chaque instance

        @property
        def house(self):
            return self._house

        @house.setter
        def house(self, value):
            if value not in ["Griffindor", "Slytherin", "Hufflepuff", "Ravenclaw"]:
                raise ValueError(f"{value} n'est pas une maison valide")
            self._house = value

        # @classmethod
        # def get(cls):
        #     name = input("Quel est le nom de l'étudiant? ")
        #     house = input("Quel est la maison de l'étudiant? ")
        #     return cls(name, house) # crée un Student avec les valeurs saisies

        def greet(self):
            print(f"Hello, I am {self.name} from {self.house}.")


harry = Student("Harry Potter", "Griffindor")
neville = Student("Neville Longbottom", "Griffindor")
draco = Student("Draco Malfoy", "Slytherin")

harry.greet()
neville.greet()
draco.greet()

print(harry)
print(neville.__dict__)

