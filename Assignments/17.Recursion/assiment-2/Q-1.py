num = input("Enter your number: ").strip()
if len(num)%2==0:
    i = 0
else:
    i=1
def digit_sum(s, i):
    if i >= len(s):
        return 0
    return int(s[i]) + digit_sum(s, i + 2)

print(digit_sum(num,i))