nums = [3,3]
n = 4
sum = 6


for i in range(len(nums)):
    for j in range(i+1 , len(nums)):
        if nums[i] + nums[j] == sum:
            numbers = []
            numbers.append(i)  
            numbers.append(j)
            
            print(numbers)
