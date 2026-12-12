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


print(type({}))

s = {'K1','K2',10,20,10,10,10,20,10,10,'K1','V1','K2'}
print(type(s),len(s))
print(s)

log1 = ['systemd','init','apache2','httpd']
log2 = ['init','apache2','prometheus','winutils']

S1 = set(log1) # typecast to set
S2 = set(log2) # typecast to set

print(S1.union(S2))
# <or>
print(S2.union(S1))

print(S1.intersection(S2))
# <or>
print(S2.intersection(S1))

print(S1.symmetric_difference(S2))
# <or>
print(S2.symmetric_difference(S1))

print(S1.difference(S2))
# <or>
print(S1-S2)
