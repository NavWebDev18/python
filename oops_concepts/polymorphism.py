#poly -> many, morphism -> forms 
# method overridding 

class Animal:
    def __init__(self,name:str,age:int) -> None:
        self.name = name
        self.age = age 

    def eat(self):
        print("I'm Eating") 

class Dog(Animal):
    def __init__(self, name:str, age:int, color:str) -> None:
        super().__init__(name, age)
        self.color = color 
    
    def eat(self): #method overridding
        print("I like to eat non-veg") 

class Cow(Animal):
    def __init__(self, name:str, age:int, color:int)-> None:
        super().__init__(name, age)
        self.color = color
    
    def eat(self): # method overridding 
        print("I like to eat veg") 

dog = Dog("max",3,"white")
cow = Cow("radha",5,"brown")
dog.eat() #output: I like to eat non-veg
cow.eat() #output: I like to eat veg