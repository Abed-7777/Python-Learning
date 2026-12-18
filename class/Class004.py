import json
data = {"name": "Rex", "age": 3}
json_str = json.dumps(data)
print(json_str)
back = json.loads(json_str)
print(back["name"])
