# iterator
# ---------//object
#
s = 'hello' # | h | e | l |l |o |
#             |_________________|
iter(s)

s = 'hello'
obj = iter(s)
#
# 1.manual -> next(obj) ->Value... StopIteration
# 2.automatic -> for loop
# 3. typecast to list
print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))

s = 'hello'
obj = iter(s)
for var in obj:
  print(var)