def f1():
    name = "pal"
    def f2():
        nonlocal name
        print(name)
    f2()
f1()