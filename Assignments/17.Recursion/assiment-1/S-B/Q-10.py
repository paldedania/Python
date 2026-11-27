ans = 1
def power(a, b):
    global ans
    ans *= a
    if b==1:
        print(ans)
        return 0
    power(a, b-1)

power(2,5)