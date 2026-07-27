def greet(fun):
    def wrapper(*args,**kwargs):
        #before
        print('hello')
        fun(*args,**kwargs)
        #after
        print('goodbye')
    return  wrapper
@greet
def sayName(name):
    print(name)
@greet
def sayEat(eat):
    print(eat)
sayName('sayarlay')
sayEat('humburger')