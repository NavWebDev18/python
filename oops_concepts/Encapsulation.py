'''
    Encapsulation is the process of wrapping data (Attributes) 
    and methods (functions) into a single unit (class) and 
    restricting direct access to the data.
    We restrict by making private attributes  or  methods ie., we cant access
    outside the class

'''

class BankAccount:
    def __init__(self,name:str, pin:int) -> None:
        self.name = name #public we can access outside class
        self.__pin = pin #private we can't access outside class
        self.__balance = 500 #private we can't access outside class

    def __checkPin(self,pin)-> bool: # private method we cant access outside class 
        return self.__pin == pin 
    
    def deposit(self,amount:int,pin:int)-> None:
        if not self.__checkPin(pin):
            print("Enter Valid Pin...🤨")
            return  
        if amount <= 0:
            print("Enter Valid amount...🤨")
            return 
        self.__balance += amount 
        print("Amount Successfully Deposited.....🙂")  

    def withdraw(self,amount:int,pin:int)->None:
        if not self.__checkPin(pin):
            print("Enter Valid Pin...🤨")
            return  
        if amount > self.__balance:
            print("Insuffient balance....😔")
            return 
        self.__balance -= amount 
        print("Amount Successfully withdrawn...😀")
    
    def get_balance(self):
        print(f"Your account balance is {self.__balance}")

ac1 = BankAccount("Naveen",1234)
ac1.deposit(100000,123)
ac1.get_balance() 
#print(ac1.__balance) private attribute cant access outside the class
#print(ac1.__checkPin()) private method cant access outside the class
