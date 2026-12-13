#getsizeof() is  used  to get  the  size of the  given value  or variable 
#  even if in python we  not give  the  data  type  but   python gives  the  data  type automatically  by  themself 

import sys

a = 10
b = 10000.5
c = "Hello"


print(sys.getsizeof(a))
print(sys.getsizeof(b))
print(sys.getsizeof(c))
