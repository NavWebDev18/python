'''
    Definition:

    Abstraction means hiding implementation details
    and showing only the essential features using abstract classes and methods to the user.    

    You know what to do
    You dont know how it works internally

    Abstract class → blueprint
    we cant create a instance/object for abstract class
    Abstract methods → must be implemented in child class complusory other we get error
    Forces child classes to follow structure 



'''

from abc import ABC, abstractmethod 

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass 
    @abstractmethod
    def perimeter(self):
        pass 

class Rectangle(Shape):
    def __init__(self,length:int, breadth: int)-> None:
        self.length = length 
        self.breadth = breadth 

    def area(self):
        print(f"area of rectangle is {self.length * self.breadth}")

    def perimeter(self):
        print(f"perimeter of rectangle is {2*(self.length + self.breadth)}\n") 


class Circle(Shape):
    def __init__(self,radius:int)-> None:
        self.radius = radius 
    
    def area(self):
        print(f"Area of circle is {3.14 * self.radius * self.radius}")

    def perimeter(self):
        print(f"perimeter/circumfrance of circle is {round(2* 3.14 * self.radius,2)}\n")

rectangle = Rectangle(5,2)
circle = Circle(10)
rectangle.area()
rectangle.perimeter() 

circle.area()
circle.perimeter()