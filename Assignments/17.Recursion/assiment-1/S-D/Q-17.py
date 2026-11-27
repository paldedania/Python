def stop_at_zero(n):
    if n == 0:
        print(n)
        return
    print(n)
    stop_at_zero(n-1)
stop_at_zero(int(input("Enter your number: ")))