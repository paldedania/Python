sum = 0
def digit_sum(n):
    global sum
    if n<10:
        sum+=n
        print(sum)
        return
    sum=n%10
    n = n//10
    digit_sum(n)
digit_sum(int(input("Enter your whole number: ")))