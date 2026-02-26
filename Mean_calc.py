user = input('enter the number of which mean is to be calculated "," seperated:    ')
num_list = user.split(',')
addition = 0
for num in num_list:
    addition += int(num)
mean = addition / len(num_list)
print(f'the mean of the given numbers is {round(mean, 2)}')
