# 2: Write a Python program to implement a class named BankAccount with the following requirements:

# The class should contain two instance variables:
# Name (Account holder name)
# Amount (Account balance)

# The class should contain one class variable:
# ROI (Rate of Interest), initialized to 10.5

# Define a constructor (init) that accepts Name and initial Amount.

# Implement the following instance methods:
# Display()displays account holder name and current balance
# Deposit()accepts an amount from the user and adds it to balance
# Withdraw() accepts an amount from the user and subtracts it from balance (Ensure withdrawal is allowed only if sufficient balance exists)
# CalculateInterest()-calculates and returns interest using formula: Interest (Amount ROI) / 100

# Create multiple objects and demonstrate all methods.

class BankAccount:
    ROI = 10.5
    
    def __init__(self,Acc_holder_Name,Account_Balance):
        self.Name = Acc_holder_Name
        self.Amount = int(Account_Balance)

    def Display(self):
        print(self.Name,self.Amount)

    def Deposit(self):
        self.Add_Amount = int(input("Please Deposite Ammount:"))  
        self.Amount = self.Amount + self.Add_Amount
        print("Total Balance is:",self.Amount)

    def Withdraw(self):
        self.Withdraw_Amount = int(input("Please Withdraw Ammount:")) 
        if self.Withdraw_Amount <=  self.Amount:
            self.Amount =  self.Amount -  self.Withdraw_Amount
            print("Withdrawal Successful!") 
        else:
            print("Cannot withdraw: Insufficient balance:")    
        
        print("Remaining Balance is:", self.Amount)

    def CalculateInterest(self):
        self.interest = (self.Amount * BankAccount.ROI) / 100
        return self.interest
    
        
        
obj1 = BankAccount("Shailesh Narwade",5000)
obj1.Display()
obj1.Deposit()
obj1.Withdraw()
print("Interest:",obj1.CalculateInterest())

print("------------------------------")

obj2 = BankAccount("pavan pawar",10000)
obj2.Display()
obj2.Deposit()
obj2.Withdraw()
print("Interest:",obj2.CalculateInterest())


