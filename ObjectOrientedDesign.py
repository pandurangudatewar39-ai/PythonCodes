class Arithmatic:
    def __init__(self,a,b):
        self.no1=a
        self.no2=b        

    def Addition(self):
        ans=self.no1 + self.no2
        return ans

    def Substraction(self):
        ans=self.no1 - self.no2
        return ans
    
print("Enter first no:")
Value1=int(input())

print("Enter second no:")
Value2=int(input())


Aobj=Arithmatic(Value1,Value2)


ret=Aobj.Addition()               
print("Addition is:",ret)

ret=Aobj.Substraction()           
print("Substraction is:",ret)