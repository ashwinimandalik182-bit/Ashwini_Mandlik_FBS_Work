# # # direct import 
# # import packages.module1
# # packages.module1.demo()
# # # print(packages.module1.m)

# # 2 Alice name import
# import packages.module1 as d
# d.demo()
# print(d.m)

# # 3 from packagenem.module.name
# # import member

# from packages.module1 import demo
# demo()

# 4 from packagename.modulename
# import members
# from packages.module1 import demo,m
# demo()
# print(m)

# 5 from packagesname.module all
from packages.module1 import*
demo()
print(m)