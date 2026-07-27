with open('./text.txt','w') as file:
   file.write("hello ladies and gentle good evening\n")

lists=['I am r zar ni and a singer']
with open('./text.txt','a') as file:
    file.writelines(lists)