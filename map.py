nums=[2,6,7,2,7,8,4]
def mapFunction(nums):
    return nums*2
print(list(map(mapFunction,nums)))

#lamda function
double_nums=list(map(lambda num:num*2,nums))
print(double_nums)