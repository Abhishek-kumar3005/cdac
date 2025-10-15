
print ((lambda x,y:x+y)(5,7))

def myfun(fun,num):
    fun(num)

disp=lambda x:[print (i) for i in range (1,x)]
myfun(disp,8)
