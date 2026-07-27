nums=[1,2,3,4,5,6,7,8,9,10]
evenNums=[]
for num in nums:
    if(num%2 == 0):
        evenNums.append(num)
print(evenNums)
#lamda function usage for small function
evenNums=list(filter(lambda  num:(num%2)==0,nums))
print(evenNums)