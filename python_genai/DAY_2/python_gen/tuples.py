# collection of different types of values
# heterogeneous collection of values
# (),index based, slicing, immutable
# Tuplename = (list of items)
# example
product_info = ("Laptop", 1200, True)
print(type(product_info))
print(len(product_info))


records = ("101, raj, sales,pune,1000", "102, ankitha, marketing, hyderabad, 1200","103, john, finance, mumbai, 1500", "104, alice, hr, delhi, 1300","105,bibu,prod,chennai, 1100")
total_cost = 0 
print("emp name\tcity")
for rec in records:
    emp_id,name,rept,city,cos = rec.split(",")
    print(name.title(), "\t", city.upper())
    total_cost += int(cos)
    print("\nTotal cost:", total_cost)
else:
  print("-" * 45)
print("End of records.")

# import module 
# config_files = module.fx()
config_files = ('/etcf1','/etc/f2','/etc/f3','/etc/f4',)
tv = list(config_files)
removed_file = tv.pop(1)
tv.append('c:\\win32\\f1.config')
tv[1] = '/etc/hosts'
config_files = tuple(tv)
print(config_files)

# lists of lists [[],[],[]]
# list of tuple [(),()]
# tuple of list ([...],[...])
# tuple of tuple ((...),(...))
#list []
# tuple ()

infra1 = ['linux', 'windows', 'macos', 'solaris']
infra2 = ['ubuntu', 'centos', 'debian', 'fedora']
infra3 = (infra1, infra2)
infra = [infra1, infra2,infra3]
print(infra)


infra[1][3] = 'arch'

# list of tuples [(...),(...)]
# example 
list_of_tuples = [(1, 2), (3, 4), (5, 6)]
print(list_of_tuples)
# tuple of tuples ((...),(...))
# tuple of tuples example
infra1 = ('linux', 'windows', 'macos', 'solaris')
infra2 = ('ubuntu', 'centos', 'debian', 'fedora')
infra3 = ('arch','gentoo','manjaro')
infra = (infra1, infra2,infra3)
print(infra)
 


