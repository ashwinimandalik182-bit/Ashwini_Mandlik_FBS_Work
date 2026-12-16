#--# 1. Demo Deirect import
# import demo
# demo.add(1,2)
# demo.greet()
# print(demo.var)


#2. From module name import member
from demo import greet
greet()

# 3 From module name import members
from demo import greet,add,var
greet()
add(12,4)
print(var)

# from