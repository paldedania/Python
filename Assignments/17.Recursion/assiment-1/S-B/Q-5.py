def countdown(n):
    if n == 0:
        print("Done!")
        return 0 
    print(n)
    countdown(n-1)

countdown(int(input("Enter a whole number: ")))