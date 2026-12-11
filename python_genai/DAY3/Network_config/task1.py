network_dict = {}
with open('network.config.py', 'r') as file:
    for line in file:
        line = line.strip() 

        if line and "=" in line:
            key, value = line.split('=', 1)
            network_dict[key.strip()] = value.strip() 

print('original network configuration:')
for key, value in network_dict.items():
    print(f'{key} = {value}')

network_dict['ONBOOT'] = 'true'
network_dict['BOOTPROTO'] = 'static'

network_dict['NETWORK'] = '192.168.1.0'
network_dict['NETMASK'] = '255.255.255.0'
network_dict['GATEWAY'] = '192.168.1.1'
network_dict['DNS1'] = '8.8.8.8'

print('\nupdated network configuration:')
for key, value in network_dict.items():
    print(f'{key} = {value}')


with open('network_config.txt', 'w') as file:
    for key, value in network_dict.items():
        file.write(f'{key} = {value}\n')


print('\nNew network configuration file created successfully!')        