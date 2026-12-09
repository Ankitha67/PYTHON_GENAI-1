# collection of unordered items
# is not index based
# is not key:value pair based
# not allow duplicate items
s = {'d1', 'd2', 'd3'}
s.add('d4')
s.update({'d5', 'd6'})
s.remove('d2')  # remove an item from the set
s.discard('d7')
s.pop()  # discard an item from the set (does not raise an error if the item does not exist)
print(s)

# union | 
# intersection & 
# difference -
# symmetric difference ^


s1 ={'ankitha','cisco', 'python','cx'}
s2 = {'raj','pharm','python','sales'}
print(s1 | s2)  # union
print(s1 & s2)  # intersection
print(s1 - s2)
print(s2 - s1)  # difference
print(s1 ^ s2)  # symmetric difference