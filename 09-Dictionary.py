# dict={
#     "DATA" : "pendrive",     # dictionary
#     "name" : " prince",
#     "age" : 35.5,
# }
# print(dict)
# print(dict["name"])
# dict["age"]=67.9            # change key value 35.5 to 67.9
# print(dict["age"])

              #NESTED DICT..
series={
    "name":"MONEY HIEST",
    "age" : {
        "tokyo":45,
        "berlin": 35,
        "professor": 38,
    }
}                             # [ DICT... METHODS]

# print(series["age"]["professor"])   # print nested dict data
# print(series.keys())  # return all keys
# print(series.values()) # return all values
# print(series.items()) # return all values in tuples
# print(series.get("age "))# return all key acc.. to value
# series.update({"city": " delhi"}) # add ney key: pairs to  dict
# print(series) 