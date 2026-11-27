n = int(input("Enter your number: "))
def sum_digits(n):
    if n < 10:
        return n
    return n % 10 + sum_digits(n // 10)


def digital_root(n):
    if n < 10:
        return n
    return digital_root(sum_digits(n))


print(digital_root(n))