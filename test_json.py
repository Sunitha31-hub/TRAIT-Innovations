import json
data() ={
    "name":"customer",
    "message":"hello",
    "sentiment":"positive"
}

with open("test.json","w") as file:
    json.dump(data, file, indent=4)
    
print("JSON file created successfully!")

with open("test.json","r") as file:
    result = json.load(file)
    
print(result)