# Conditionals program means the programs that can deal with conditions in python 
# for this we can do it with if else & elif


a=int(input())
if a >= 5:
    print(f"yes the number is {a}")
elif a<=6:
    print(f"you cannot do coding because number is {a}")
else:
    print("nothing comes")

# spam words 
w1="discount"
w2="free "

message=input("enter your message")

if w1 in message or w2 in message:
    print("this message is a spam")   




# Relational Operators: It's used to evaluate the conditions in conditional programs

# ==, <=,>=, <, >