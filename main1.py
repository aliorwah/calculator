def subtract(p, o):
    return p - o

def add(p, o):
    return p + o

def multiply(p, o):
    return p * o

def divide(p, o):
    return p / o

print("please select your operation")
print("1.add")
print("2.subtract")
print("3.multiply")
print("4.divide")
choice = (input("enter your choice 1/2/3/4: "))

num1 = int(input("enter first number: "))
num2 = int(input("enter second number: "))

if choice == '1':
    print(num1, "+", num2, "=", add(num1, num2))
    
elif choice == '2':
    print (num1, "-", num2, "=", subtract(num1,num2))

elif choice == '3':
    print (num1, "*", num2, "=", multiply(num1,num2))

elif choice == '4':
    print (num1, "/", num2, "=", divide(num1,num2))

else:
    print("invalid input")