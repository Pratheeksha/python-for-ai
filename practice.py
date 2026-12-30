class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating.")

    def sleep(self):
        print(f"{self.name} is sleeping.")


class Dog(Animal):
    def bark(self):
        print(f"{self.name} is barking.")


my_dog = Dog("Buddy")
my_dog.eat()    # Buddy is eating.
my_dog.sleep()  # Buddy is sleeping.
my_dog.bark()   # Buddy is barking.
