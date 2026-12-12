# List is a collection of different types of values 
print(type([]),type(()))

device_info = ('STM32','12V',4590.32,True)
print(type(device_info),len(device_info))

print(device_info[0])
print(device_info[-1])
print(device_info[-2:])

for var in device_info:
  print(var)

v1 = ()
print(type(v1))

v2 = (10) # same as v2 = 10
print(type(v2))

v3 = (10,)
print(type(v3))

v4 = 10,20
print(type(v4))  

# Multiple initialization
# -------------------------
# variable1,variable2,variable3,...Vn = Value1,value2,value3..Vn

v1,v2,v3 = 100,'demo1','4KB'
#
print("v1=",v1)
print("v2=",v2)
print("v3=",v3)

# split() - split single data ->multiple values//list

s = '101,raj,sales,pune,1000'
print(type(s),len(s))
s_list = s.split(',')
print(s_list)
print(type(s_list),len(s_list))

eid,ename,edept,eloc,ecost = s_list

print(f'Emp name is:{ename} working dept is:{edept}')
tax = int(ecost) * 0.18
gs = tax + int(ecost)
print(tax)
print(gs)

infra1 = ['Linux','bash','root','16Gb-RAM','i5']
infra2 = ['OL5','KSH','userA','8Gb-RAM','i3']
infra3 = ['OL6','TCSH','userB','8Gb-RAM','i7']
## Vs
infra = [ infra1,infra2,infra3] # List of List
print(infra)

print(infra[0])
print(infra[0][0])
print(infra[0][1])
print(infra[0][2])
print(infra[0][-1])
