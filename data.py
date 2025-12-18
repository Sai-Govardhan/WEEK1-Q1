#24331A05I6

name=input("Enter your name : ")
print(name,"is a",type(name),"type")

Id=int(input("Enter your roll no : "))
print(Id,"is a",type(Id),"type")

cgpa=float(input("Enter your cgpa : "))
print(cgpa,"is a",type(cgpa),"type")

'''
grade=char(input("Enter your grade : "))
print(grade,"is a",type(grade),"type")

NameError: name 'char' is not defined
'''
grade=input("Enter your grade : ")[0]
print(grade,"is a",type(grade),"type")

#adding data types

a=10
b=11.2
c="sai"
print("Int + Float = ",a+b)

#print("Int + Str = ",a+c)  -  TypeError: unsupported operand type(s) for +: 'int' and 'str'

print("Str + Str = ",c + c)
