num = 1
def countdown(n):
    global num
    if n<1:
        return 0 
    print(num)
    num+=1
    countdown(n-1)

countdown(int(input("Enter a whole number: ")))