def collatz(number):
    if number%2 == 0:
        return number//2
    else:
        return (3*number)+1
flag = True
input_num = int(input("Enter a  number: "))
while flag:
    input_num = collatz(input_num)
    print(input_num)
    if input_num == 1:
        flag = False


