port_number = input('Enter port number: ')
if int(port_number) > 5001 and  int(port_number) < 6000:
    app = "CRM"
else:
    app = "demoApp"

print(f'App nmameis:{app} running  port {port_number}')

login_name = input('Enter login_name: ')
if login_name == "admin" or login_name == "root":
    port = input('Enter port number: ')
    if int(port) > 5001 and int(port) < 6000:
        app = "CRM"
    else:
        app = "demoApp"
    print(f'App_name is: {app}, running on port {port}')
else:
   print("sorry you are not admin")



   shell_name = input('Enter shell name: ')
   if shell_name == "bash":
       fname = '/etc/bashrc'

   elif shell_name == "ksh":
       fname = '/etc/kshrc'

   elif shell_name == "csh":
       fname = '/etc/cshrc'
   else:
       shell_name = 'bin/nologin'
       fname = '/etc/profile'
print(f'Shell name is: {shell_name} and profile filename is: {fname}')

