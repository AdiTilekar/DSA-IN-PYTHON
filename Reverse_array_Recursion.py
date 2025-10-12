num = [5,6,7,8 ,9 ,10]
left = int(input("Enter left index: "))-1
right = int(input("Enter right index: "))-1
def rev(num,left,right):
    if left>=right:
        return
    num[left],num[right]=num[right],num[left]
    rev(num,left+1,right-1)
rev(num,left,right)
print(num)