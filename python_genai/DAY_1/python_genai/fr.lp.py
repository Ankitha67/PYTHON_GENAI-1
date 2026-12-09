# for variable in inputcollection
#<code block>
# in is the keyword 
# example
string = '123456789'
sum = 0 
for i in range(len(string)):
    sum += int(string[i])
print(f'sum of {string} is  {sum}')