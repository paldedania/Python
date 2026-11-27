digit = 0
def max_digit(n):
    global digit
    if n<1:
        print(digit)
        return 
    if digit< n%10:
        digit = n%10
    max_digit(n//10)
max_digit(int(input("Enter your number: ")))