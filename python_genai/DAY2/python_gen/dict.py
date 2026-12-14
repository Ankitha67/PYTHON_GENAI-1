# # dictionary is collection of items - key:value pairs 
# # not index based 
# # mutable 
# # dict key must be unique ; value can be duplicate
# # {}
# # dictName ={'key1':'value1','key2':'value2','key3':'value3'}
# # key | value 
# # key is one record and value is another key 
# # we can prepare n no of record 
# # os env - dict 
# # system property data - dict 
#  # webscrabing, online from - dict 
#  # JSON object - dict 
#  # metadata - dict 
# #  to delete  nth record from the dict 
# # dictname.pop() removed value 
# # inputkey in dictname ->bool 
# divices = {}
# print(f'No of devices:{len(divices)}')
# c = 0
# while (c < 5):
#     k = input('enter device ID: ')
#     dname = input('enter device name: ')
#     if k in divices:
#         print(f'sorry the devices{k} is already exists')
#         continue
#     else:
#         divices[k] = dname
#     c += 1


# print(f'\nNo.of devices:{len(divices)}')
# print('list of devices:')
# for key in divices:
#     print(f'{key}: {divices[key]}') 

# e1 = {'eid':[101,103,103],
#       'ename':['Alice','Bob','Charlie'],
#       'edept':['HR','IT','Finance'],
#       'eplace':{'NY':'New York','LA':'Los Angeles','SF':'San Francisco'}
#        }  
# print(e1['eid'][0])
# print(e1['ename'][0])
# print(e1['edept'][0])
# print(e1['eplace']['NY'])

# print(type(divices))
 # list of dictionaries representing instances
instances = [
    {
        'os_name': 'Linux',
        'vm.config': '4vCPU, 8GB RAM',
        'ip_address': '192.168.1.1',
        'port_number': 22
    },

]
print(instances)
 # dictionary of lists 
instances_dict = {
    'os_name': ['Linux', 'Windows'],
    'vm.config': ['4vCPU, 8GB RAM', '8vCPU, 16GB RAM'],
    'ip_address': ['192.168.1.1', '192.168.1.2'],
    'port_number': [22, 3389]
}
print(instances_dict)


emp = {'eid':123,'ename':'Raj','edept':'sales'}
print(type(emp))
print(len(emp))
  

