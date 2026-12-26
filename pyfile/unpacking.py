print(divmod(19,5))

t = (19,3)

print(divmod(*t))

quotent, reminder = divmod(*t)

import os

_, filename = os.path.split('/home/deepak/projects/practice/practice/datafile/final_clean.csv')
print(filename)


a, b, c , *d = range(7)

print(a,b,c,d)
x, *y, z = range(8)
print(x,y,z)

def func(a, b, c, *d):
    return a, b, c, d

print(func(*[1,2],3, *range(6,8)))

print({*range(6),7})


metro_areas = [
('Tokyo', 'JP', 36.933, (35.689722, 139.691667)),
('Delhi NCR', 'IN', 21.935, (28.613889, 77.208889)),
('Mexico City', 'MX', 20.142, (19.433333, -99.133333)),
('New York-Newark', 'US', 20.104, (40.808611, -74.020386)),
('São Paulo', 'BR', 19.649, (-23.547778, -46.635833)),
]

def main():
    print(f'{"":15} | {"latitude":>9} | {"longitude":>9}')
    for name, _ , _, (lat, lon) in metro_areas:
        if lon <= 0:
            print(f'{name:15} | {lat:9.4f} |{lon: 9.4f}')

if __name__ == '__main__':
    main()
