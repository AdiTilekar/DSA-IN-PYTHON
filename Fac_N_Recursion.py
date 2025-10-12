"""Factorial of a number using recursion"""
def fac(num):
    if num ==0 or num ==1:
        return 1
    return num*(fac(num-1))
print(fac(4))