for i in range(1,21):
    print(i)

num_list = list(range(1, 1000001))
# for num in num_list:
#     print(num)

print(f" minimum of the num_list is {min(num_list)} \n")
print(f" maximum of the num_list is {max(num_list)} \n")
print(f" Sum of the element in num_list is {sum(num_list)} \n")

odd =[o for o in range(1,20,2)]
print(odd)

multiple_of_three = [3*mot for mot in range(1,10)]
print(f"\n multiple of three")
for num in multiple_of_three:
    print(num)

cubes =[num**3 for num in range(1,11)]
print(f"\ncube nums are ")
for cube in cubes:
    print(f" {cube}")
