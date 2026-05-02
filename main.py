# find the missing number

array = [1,4,3,2,6]
array.sort()

for i in range(len(array)):
    if array[i] != array[i+1] - 1:
        print(f"The missing number is {array[i]+1}.")
        break