def reverse_text(t):
    if len(t) <= 1:
        return t
    return t[-1] + reverse_text(t[:-1])

print(reverse_text(input("Enter a string: ")))