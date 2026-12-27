class Arithmatic:
#ret=Addition(self,value1,value2)
    def Addition(no1,no2):
        ans=no1+no2
        return ans

    def Substraction(no1,no2):
        ans=no1-no2
        return ans
    
Aobj=Arithmatic()
print("Enter first no:")
Value1=int(input())

print("Enter second no:")
Value2=int(input())

#ret=Addition(self,value1,value2)
ret=Aobj.Addition(Value1,Value2)                #issue/error
print("Addition is:",ret)

ret=Aobj.Substraction(Value1,Value2)            #issue/error
print("Substraction is:",ret)