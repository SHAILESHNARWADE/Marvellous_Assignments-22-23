#1: Write a program to implement class named Demo with the following Specification:

# The class should contain two instance variables: nol and no2.
# The class should contain one class variable named Value.
# Define a constructor (init) that accepts two parameters and initializes the instance variables.

# Implement two instance methods:
# Fun()-displays the values of instance variables no1 and no2.
# Gun()-displays the values of instance variables no1 and no2

# Create two objects of the Demo class as follows:
# Obj1 Demo (11, 21)
# Obj2 Demo (51, 101)

# Call the instance methods in the given sequence:
# Objl.Fun()
# Obj2.Fun()
# Objl.Gun()
# Obj2.Gun()
class Demo:
  Value = "this is class Variable"   # this is class variable
  
  def __init__(self,No1,No2):  # instance variable
    self.No1 = No1
    self.No2 = No2

  def fun(self):    # instance method
      print("inside fun method:", self.No1,self.No2)
      

  def gun(self):    # instance method
      print("inside gun method:", self.No1,self.No2)
     
  
obj1 = Demo(11,21)    # Obj Created
obj2 = Demo(51,101)
      
obj1.fun()  
obj2.fun() 
print(Demo.Value)
obj1.gun()  
obj2.gun()

