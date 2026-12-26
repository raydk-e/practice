# Grouping with Parentheses

# import re

# phonereg = re.compile(r'(\d\d\d)-(\d\d\d)-(\d\d\d\d)')
# mo = phonereg.search("Mr Akash has a phone number of 335-453-9031")
# print("I find", mo.group())
# print("Pahela", mo.group(1))
# print("Dusra", mo.group(2))

# area, mid, last = mo.groups()

# print("area=", area, " last=", last)


# Matching Multiple Groups with the Pipe
import re
anyname = re.compile(r'Kutta|Kamina')
mo = anyname.search("I saw a Kutta Kamina eating remining food")
print(mo.group())
