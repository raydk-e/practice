t = ('Odhisa', 'bbsr')
print('%s-%s' %t)

name_age = [('Deep', 12), ('Moun', 14), ('Ash', 18)]

for s in name_age:
    print('%s->%s' %s)

for name, _ in name_age:
    print(name)

name, age, company, title, salary =('Purnima', 29, 'tcs', 'ITA', 37000)
print (f'{name} - {company}')

name_sal =  lambda n, s: f" Name: {n} , Salary : {s}"
print(name_sal(name, salary))

for n in range(9):
    sqr = lambda n: n*n
print(sqr)

print (t.__iter__())
