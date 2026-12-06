# data type is dictionary /json object


# import json
# jsn_file={"Name": "Shiavm","Course" :"BCA"}

# print(type(jsn_file))


#Data type python object (loads)


# import json
# jsn_file='{"Name": "Shiavm","student" :true}'

# py_obj=json.loads(jsn_file)
# print(type(py_obj), py_obj)


#reverse (dumbs)


# import json
# pyth_obj= {
#             "Name": "Shiavm",
#             "student" :True
#           }

# json_obj=json.dumps(pyth_obj)
# print(type(json_obj), json_obj)



#json file load(read)


# import json
# with open("JSON.json","r") as f:
#     pyth_obj= json.load(f)
#     print(type(pyth_obj),pyth_obj)


#reverse(dump)

import json

d={"name":"shiavm","Studnt":True}

with open("JSON.json" ,"w") as f:

  json.dump(d,f, indent=4,sort_keys=True)


