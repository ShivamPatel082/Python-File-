f = open("textt.txt" ,"w")
f.write("shivam he kha de bete!")
f.close()

f = open("textt.txt","r")
print(f.read())