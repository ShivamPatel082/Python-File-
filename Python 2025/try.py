f = open("Testfile.txt", "a")
f.write("Now the file has more content!")
f.close()

f = open("Testfile.txt", "r")
print(f.read())
