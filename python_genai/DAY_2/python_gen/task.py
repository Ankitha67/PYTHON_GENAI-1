devices = [] # empty list
print(f'No.of devices:{len(devices)}')

c = 0
while(c < 5):
  dname = input('Enter a device name:')
  devices.append(dname) # add input data to an existing list
  c = c + 1
print(f'\nNo.of devices:{len(devices)}')
print('List of devices:-')
for var in devices:
  print(var)




devices = [] # empty list
print(f'No.of devices:{len(devices)}')

c = 0
while(c < 5):
  dname = input('Enter a device name:')
  if dname in devices:
    print(f'Sorry the device {dname} is already exists')
    continue
  else:
    devices.append(dname) # add input data to an existing list
  c = c + 1
print(f'\nNo.of devices:{len(devices)}')
print('List of devices:-')
for var in devices:
  print(var)
  