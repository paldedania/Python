ans = 0
def sum_to(n):
    global ans
    if n == 0:
        print(ans)
        return
    ans += n
    sum_to(n-1)
sum_to(int(input("Enter a whole number: ")))
