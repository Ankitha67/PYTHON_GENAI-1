# code block set of statements/code/instruction 
# code reusable 
# 1. function definition 
# def functionName():
# def -> keyword to define a function
# 2. function call-to invoke a definition
#   functionName()
# Functional programming 
# 1. lambda 
# 2. list comprehension 
# 3. iterator generator 
# 4.map, filter <== functional code

# 1. lambda 
# python keyword 
# ->unnamed function 
# functiona call with args and return value 
# lambda <list of args>:basicoperation
# example:
def f1(a1, a2):
    return a1 + a2
f1(10,20)

f2 = lambda a1,a2:a1+a2
f2(10,20)
print(f1(10,20))
print(f2(10,20))

#list comprehension 
# list append operation 
L = []
for var in [10,20,30,40,50]:
    if (var > 30):
        r = var + 100 
        L.append(r)
    else:
        r = var + 500 
        L.append(r)
print(L)

# iterators 
#---//object 
# s = "hello"
# iter(s)
 #<str_asc00_iterator at ex7985acbfb100>

s = "hello"
obj = iter(s)
print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))

# generator 
# function -returns an iterator 
# yield 
# example:
def fA():
  return 10

def fB():
  yield 10

print(type(fA),type(fB))
print('')
print(type(fA()))
print(type(fB()))

# map(function,collection)-> generator 
# filter(function,collection)-> generator
print(list(map(lambda a:a+100,[10,20,30,40,50])))
print(list(map(lambda a:a >30,[10,20,30,40,50])))
print(list(filter(lambda a:a >30,[10,20,30,40,50])))

fobj = open('r1.log','r')
s1 = fobj.read()
fobj.close()
print(s1)
print('other operation-1')
fobj = open('r1.log','r')
s1 = fobj.read()
fobj.close()
print(s1)
print('next operation-2')
print('End of the line')