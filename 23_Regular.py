import re
# p='python is 1ahiht level languag1r111e,python is1 simple,py1thon is powefu1l,roburst-python is roburst'
# x='python'
# y='hello'
# a=re.search(x,p)
# print(a)
# b=re.search(y,p)
# print(b)
#
# c=re.findall(x,p)
# print(c)
# d=re.findall(y,p)
# print(d)

#
# p='python is 10 ahiht level languag 1 r 10 10  1000   10101010101 1e,python is1 simple,py1thon is powefu1l,roburst-python is roburst'
# z=r'100*'
# e=re.findall(z,p)
# print(e)
#
# p=('1 12 123 1234 12345 123456 1234567 12345678 12345678 123456789')
# r=r'[0-9]{3,7}'
# s=re.findall(r,p)
# print(s)

import re
from datetime import datetime

p = input('enter a date (format dd-mm-yyyy): ')

x = r'^(0[1-9]|[12][0-9]|3[01])-(0[1-9]|1[0-2])-\d{4}$'

a = re.search(x, p)

if not a:
    print("invalid format")
else:
    try:
        datetime.strptime(p, "%d-%m-%Y")
        print("valid date")
    except ValueError:
        print("invalid date")
