# Inheritance concept (python)   
class Animal:
    def __init__(self,name:str,age:int):
        self.name = name
        self.age = age

    def eat(self):
        print("I'm eating now")

    
    def sleep(self):
        print("I want to sleep")

class Dog(Animal):
    def __init__(self,name:str, age:int, breed:str):
        super().__init__(name,age)
        self.breed = breed

    def bark(self):
        print("bow bow") 
    

    def display(self):
        print(f"dog name is {self.name} and age is {self.age} years and breed is {self.breed}")

class Cat(Animal):
    def __init__(self,name:str, age: int, color:str):
        self.color = color
        super().__init__(name,age) 
    
    def display(self):
        print(f"cat name is {self.name} and age is {self.age} years and color is {self.color}")

cat = Cat("mimi",2,"white")
dog = Dog("Max",3,"Aggressive breed")

cat.eat()
cat.eat()
dog.eat()
dog.eat()