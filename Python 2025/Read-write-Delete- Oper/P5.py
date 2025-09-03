import os
if os.path.exists("textt.txt"):
    os.remove("textt.txt")
else:
    print("the file does not exists")