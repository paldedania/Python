def is_prime(n):
    def check_divisor(divisor):
        if divisor * divisor > n:
            return True
        if n % divisor == 0:
            return False
        return check_divisor(divisor + 1)

    return check_divisor(2)


print(is_prime(29))  # True