numbers=[2,7,102,48,71]
sum=0
for i in numbers:
    sum+=i
    print("Addition of all numbers ",sum)
avg=sum/(len(numbers))
print("The average of all the numbers is ",avg)
numbers.sort()
print("The smallest number is ",numbers[0])
print("The largest number is ",numbers[-1])