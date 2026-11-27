text = input("Enter your string: ")
def contains_only_digits(text):
    if not text:
        return True
    return "0" <= text[0] <= "9" and contains_only_digits(text[1:])


print(contains_only_digits(text))  
