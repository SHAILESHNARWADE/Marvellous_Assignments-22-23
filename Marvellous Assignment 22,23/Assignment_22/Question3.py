# 3: Write a Python program to implement a class named Arithmetic with the following characteristics:
# The class should contain two instance variables: Valuel and Value2.
# Define a constructor (init) that initializes all instance variables to 0.

# Implement the following instance methods:
# Accept()-accepts values for Valuel and Value2 from the user.
# Addition() returns the addition of Valuel and Value2.
# Subtraction () returns the subtraction of Valuel and Value2.
# Multiplication()returns the multiplication of Valuel and Value2.
# Division() returns the division of Valuel and Value2 (handle division by zero properly).

# Create multiple objects of the Arithmetic class and invoke all the instance methods.

class Arithmetic:
    def __init__(self):
       self.Value1 = 0
       self.Value2 = 0

    def Accept(self):
        self.Value1 = int(input("Enter First Value :"))
        self.Value2 = int(input("Enter Second Value :"))

    def Addition(self):
        print("Addition is :",self.Value1 +  self.Value2)

    def Substraction(self):
        print("Substraction is :",self.Value1 - self.Value2)     
       
    def Multiplication(self):
        print("Multiplication is :",self.Value1 * self.Value2)   

    def Division(self):
        if self.Value1 and self.Value2 != 0:
            print("Division is :",self.Value1 / self.Value2)
        else:
            print("Not Divisible by Zero")


obj1 = Arithmetic()

obj1.Accept()
obj1.Addition()
obj1.Substraction()
obj1.Multiplication()
obj1.Division()

print("-----------------------------")

obj2 = Arithmetic()

obj2.Accept()
obj2.Addition()
obj2.Substraction()
obj2.Multiplication()
obj2.Division()