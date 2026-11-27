text=input("Enter your string: ")
c=input("Enter  your char: ")
def remove_character(text, c):
    if not text:
        return ""

    rest = remove_character(text[1:], c)
    if text[0] == c:
        return rest
    return text[0] + rest


print(remove_character(text, c))  