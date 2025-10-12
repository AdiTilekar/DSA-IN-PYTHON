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