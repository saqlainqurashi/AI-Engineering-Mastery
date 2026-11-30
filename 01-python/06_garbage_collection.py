# Python manages memory automatically using two primary mechanisms in CPython:
# - Reference counting.
# - Cyclic garbage collection.


# Reference Counting
# Reference counting tracks how many references point to an object. When an ordinary object's reference count reaches zero, CPython generally deallocates it immediately.


import sys

a = [1, 2, 3]
print(sys.getrefcount(a))  # Typically 2

b = a
print(sys.getrefcount(a))  # Typically 3

del b
print(sys.getrefcount(a))  # Typically 2



# Garbage Collection (GC)
# Garbage collection automatically reclaims unreachable objects, including circular references that reference counting alone cannot handle.


a = []
b = []

a.append(b)
b.append(a)

del a
del b


# Although both variable names are deleted, the lists still reference each other. The cyclic garbage collector detects that these objects are unreachable and can reclaim them.


import gc

a = []
b = []

a.append(b)
b.append(a)

del a
del b

collected = gc.collect()

print("Objects collected:", collected)


# What is a memory leak?
# A memory leak occurs when memory that is no longer needed remains allocated unintentionally.