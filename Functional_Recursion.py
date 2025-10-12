"""Parameterized & Functional Recursion"""
def func(sum,i,N):
    if i>N:
        print(sum)
        return
    func(sum+i,i+1,N)
func(0,1,5)
print("Executed") 

"""Sum of N natural numbers using functional recursion"""
def fun(N):
    if N==1:
        return 1
    return N+fun(N-1)
print(fun(5))
print("Executed") 