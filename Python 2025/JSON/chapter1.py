import json
x= '{ "name": "shivam ", "age": 23, "City":"Varanasi "}'
y=json.loads(x)
print(y["age"])
    
