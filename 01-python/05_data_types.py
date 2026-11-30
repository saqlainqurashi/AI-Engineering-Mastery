# There will be container creation in RAM once you assign any variable


# In Python, an identifier is the name you give to a program element—such as a variable, function, class, or module


# Data Types in Python
# Category	Data type	Example	    Mutable
# Numeric	int	        100	        No
# Numeric	float	    3.14	    No
# Numeric	complex	    2+3j	    No
# Boolean	bool	    True	    No
# Text	    str	        "Python"	No
# Sequence	list	    [1, 2, 3]	Yes
# Sequence	tuple	    (1, 2, 3)	No
# Sequence	range	    range(10)	No
# Mapping	dict	    {"rank": 8}	Yes
# Set	    set	        {1, 2, 3}	Yes
# Set	    frozenset	frozenset([1, 2])	No
# Binary	bytes	    b"AI"	No
# Binary	bytearray	bytearray(5)	Yes
# Binary	memoryview	memoryview(b"AI")	Depends on buffer
# None	    NoneType	None	No


# Property	List	Tuple	Set	    Dictionary
# Syntax	[]	    ()	    {1,2}	{"a":1}


a = 10
b = 2.5

result = a + b
print(type(result))  # float

c=int("100")          # 100
float("3.14")       # 3.14
list((1, 2, 3))     # [1, 2, 3]
set([1, 1, 2, 3])   # {1, 2, 3}
str(100)            # "100"

print(type(c))


a = [1, 2, 3]
b = a.copy()

b.append(4)

print(a)
print(b)
print(b is a)


import copy

a = {"scores": [80, 90]}
b = copy.copy(a)
c = copy.deepcopy(a)

b["scores"].append(100)

print(a)
print(b)
print(c)