symbol = '*&^%$#@'

code = [ord(c) for c in symbol]

print(code)

codet = [(ord(c),c) for c in symbol]
print(codet)

onlyt = tuple(ord(c) for c in symbol)
print(onlyt)

import array
ar = array.array('l', (ord(c) for c in symbol))

print(ar)

color = ['green', 'yellow']
size = ['S', 'M', 'L']
for tshirt in (f'{s} - {c}' for s in size for c in color ):
     print(tshirt)

