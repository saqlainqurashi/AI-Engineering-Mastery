# function programming is means using the functions already available like map
# filter, reduce etc


numbers = [10, 15, 20, 25, 30, 35]
# Use map() to multiply every number by 2.

x=list(map(lambda x: x**2, numbers))

# Use filter() to select numbers greater than 20.

y=list(filter(lambda x:x>20,numbers))

# Use reduce() to calculate the product of all numbers.
from functools import reduce
z= reduce(lambda x,y:x*y, numbers)
print(z)


# Use list comprehension to square only even numbers.

seq=list(x**2 for x in numbers if x % 2 ==0)
print(seq)