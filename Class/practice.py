count = 0
def fun(n,count):
    if n == count:
        return
    count +=1
    print(count)
    fun(n,count)
fun(5,count)