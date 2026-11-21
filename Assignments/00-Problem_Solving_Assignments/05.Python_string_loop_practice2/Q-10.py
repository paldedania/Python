S = input("Enter: ")
longest = 1

for start in range(len(S)):
    for end in range(start, len(S)):
        palindrome = True
        left = start
        right = end
        while left < right:
            if S[left] != S[right]:
                palindrome = False
                break
            left += 1
            right -= 1
        if palindrome:
            length = end - start + 1
            if length > longest:
                longest = length

print(longest)
