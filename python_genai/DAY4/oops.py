# OOPS 
# class
# object 
# methods 
# inheritance 


# class -type
# atributes
# class classname:
# attributes 
# python user defined class is mutable 
# using classname -we can access class attribute 
# example:
class product:
    pid = 100
    pcost = 500
    pstatus= True 
print(type(product))


class box:
  box_id = 105

print(box.box_id) # 105

box.box_id = 505
print(box.box_id) # 505

box.box_id = 'B123'
print(box.box_id) # 'B123'
print(box.box_id) # 'B123'


# methods 
# self is current object 
class product:
    pcost = 500.0
    def f1(self,pc):
        print('B',self.pcost)
        self.pcost = pc

obj1 = product()
print('A',obj1.pcost)
obj1.f1(600)
print('C',obj1.pcost)



# Task 
        