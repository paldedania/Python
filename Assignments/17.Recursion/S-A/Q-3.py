def count(n):
    if n == 0:
        return

    count(n + 1)
count(2)

# it does not stop becaude the recursion case is not proper it should lead towards the base case but here its oppostie because its increasion insted of decreasing 