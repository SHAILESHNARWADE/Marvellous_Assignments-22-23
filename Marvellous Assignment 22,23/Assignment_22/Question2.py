#2:Write a program to implement a class named circle with the following Requirements:
# The class should contain three instance variables: Radius, Area, and Circumference.
# The class should contain one class variable named PI. initialized to 3.14.
# Define a constructor (init) that initializes all instance variables to 0.0.

# Implement the following instance methods:
# Accept()accepts the radius of the circle from the user.
# CalculateArea() calculates the area of the circle and stores it in the Area variable.
# CalculateCircumference() calculates the circumference of the circle and stores it in  the Circumference variable.
# Display()displays the values of Radius, Area, and Circumference.

# Create multiple objects of the Circle class and invoke all the instance methods for each object.

class circle:
  PI = 3.14

  def __init__(self):    # instance variables
    self.Radius = 0.0
    self.Area = 0.0 
    self.Circumference = 0.0

  def Accept(self,):    # instance method Created
    self.Radius = float(input("Enter Radius :"))


  def CalculateArea(self):
    self.Area =  circle.PI * self.Radius * self.Radius


  def CalculateCircumference(self): 
    self.Circumference = 2 * circle.PI * self.Radius

  def Display(self):
    print("Radius",self.Radius)  
    print("Area",self.Area) 
    print("Circumference",self.Circumference) 


obj1 = circle()   # obj1 created

obj1.Accept()     # instance method called
obj1.CalculateArea()
obj1.CalculateCircumference()
obj1.Display()

print("-----------------------------------")

obj2 = circle()  # obj2 created

obj2.Accept()    # instance method called
obj2.CalculateArea()
obj2.CalculateCircumference()
obj2.Display()










