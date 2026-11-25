def f1():
    x = 10
    def f2():
        y=10
        return y
    return f2()
print(f1())