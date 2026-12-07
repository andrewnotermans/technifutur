class Wizard:
    def speak(self):
        print("I am a wizard")

class Student:
    def speak(self):
        print("I am a student")

class Professor:
    def speak(self):
        print("I am a professor")

persons = [Wizard(), Student(), Professor()]
for person in persons:
    person.speak()