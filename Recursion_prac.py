print("Script started")

Count = 0

def Recursion():
    global Count
    if Count == 5:
        return
    Count += 1
    Recursion()
    print("Done")
Recursion()