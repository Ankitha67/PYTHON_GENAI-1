#looping statements
#code block- block will execute more than one time 
# 1.conditional style loop - while 
# use break key word to exit from the loop
# i=0
# while i<5:
#     print(i)
#     i+=1
pin = 3456
count = 0
max = 3
while (count < max):
    p = int(input("Enter pin: "))
    count += 1
    if int(p) == pin:
        print(f"Success pin is matched - {count}")

        break
    
if int(p) != pin:
    print("pin is blocked")