num = int(input("Enter your number: "))
length = len(str(num)) - 1

def rev(num, length):
    if length == 0:
        return num
    a = num % 10
    return (a * (10 ** length)) + rev(num // 10, length - 1)

print(rev(num, length))
