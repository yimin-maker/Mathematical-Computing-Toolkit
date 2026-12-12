def validateinteger(a):
    if type(a) is not int:
        raise TypeError("Input must be an integer")
    return True
def validatepositive(a):
    if a<0:
        raise ValueError("Input must be positive")
    return True
def gcd(a,b):
    while b!=0:
        reminder=a%b
        a=b
        b=reminder
    return a

a=int(input("Enter an integers"))
b=int(input("Enter another integers"))
print(validateinteger(a),validateinteger(b))
print(validatepositive(a),validatepositive(b))
n=gcd(a,b)
print(n)
#求两个数的最大公约数
# Version 2: improve code documentation










