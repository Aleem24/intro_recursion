"""
n! = n*(n-1)*(n-2)*........*3*2*1

5! =  5*4*3*2*1 = 120

"""

num = int(input("Enter the number: "))
def factorial(n):
    if n == 1:
        return 1
    return n*factorial(n-1)

print(factorial(num))