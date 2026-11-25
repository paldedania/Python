def f1():
    def f2():
        def f3():
            return 1
        print(f3())
        return 2
    print(f2())
    return 3
print(f1())