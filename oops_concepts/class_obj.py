class Student:
    def __init__(self,name:str, age: int, gender:int)-> None:
        self.name = name
        self.age = age
        self.gender = gender 

    def display(self) -> None:
        print(f"student name is {self.name}. He's {self.age} years old")

s1 = Student("Naveen",23,"male")
s2= Student("Malli",23,"male")
s1.display()
s2.display()




