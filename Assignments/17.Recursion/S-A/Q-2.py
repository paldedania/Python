def total(n):
    if n == 0:
        return 0

    return n + total(n - 1)


#  in this the base case is  
# if n == 0:
# return 0

# because of it recursion stops