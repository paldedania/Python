def answer(n):
    if n == 0:
        return 0

    n + answer(n - 1)

print(answer(3))

# it will give error as there is no return statemnet 
# if we consider return at line 5 then it will be 6
