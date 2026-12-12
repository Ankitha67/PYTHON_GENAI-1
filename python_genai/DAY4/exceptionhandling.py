# Exception handling 
# 1. syntax error 
# 2 Logical error 
# try :
#<code -< monitoring>


# except 

print("Test-1")
print("Test-2")
print("Test-3")
var = 120
try:
    print(VAR)
except Exception as eobj:
    print(eobj)
else:
    print(var+100)
finally:
    print(f'Var value is:{var}')
print("Test-4")
print("Test-5")
try:
    fobj = open('invalidFile','r')
except Exception as eobj:
    print(eobj)
else:
    for var in fobj: # generator
        print(var)

print("End of the line")

try:
  login_name = input('Enter a login name:')
  if(login_name != 'root'):
    raise ValueError('Sorry your not a root user')
except Exception as eobj:
  print(eobj)
else:
  print('Login is Success')


import logging
# help(logging.basicConfig)
logging.basicConfig(filename='app.log',level=logging.INFO)
logging.info('Operation is done')

logging.info('Demo1')