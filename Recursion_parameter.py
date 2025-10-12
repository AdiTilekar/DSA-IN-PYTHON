"""Head recursion with parameter"""
def fun(I,N):
    if I>N:
        return
    print(I)
    fun(I+1,N)
fun(1,5)
print("Script ended")

"""Tail recursion with parameter"""
def tail(I,N):
    if I>N:
        return
    tail(I+1,N)
    print(I)
tail(1,5)
print("Script ended")

"""N to 1 using head recursion"""
def Nto1(N):
    if N==0:
        return
    print(N)
    Nto1(N-1)
Nto1(5)
print("Script ended")

"""1 to N using tail recursion"""
def OnetoN(N):
    if N == 0:
        return
    OnetoN(N-1)
    print(N)
OnetoN(5)
print("Script")