def f():
    pass

def g():
    ...

def h():
    return ...

print(f())
print(g())
print(h())
def show(x=...):
    if x is Ellipsis:
        print("你没有传参数")
    else:
        print("你传入了", x)

show()
show(None)
show(0)