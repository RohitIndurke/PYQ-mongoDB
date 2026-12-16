from pymongo import MongoClient

client  =  MongoClient("mongodb://127.0.0.1:27017/")

db = client["pyq"]
emps = db["Employee"]

data =[{"Emp-id":101,"Name":"Rohit","Dept":"CS","sal":40000,"Exp":15},
       {"Emp-id":102,"Name":"Shiv","Dept":"CA","sal":50000,"Exp":6},
       {"Emp-id":103,"Name":"Atharv","Dept":"Bank","sal":90000,"Exp":25},
       {"Emp-id":104,"Name":"Omsai","Dept":"HR","sal":40000,"Exp":7},
       {"Emp-id":105,"Name":"Yash","Dept":"CORE","sal":27000,"Exp":5},
       ]
emps.insert_many(data)
for emp in emps.find():
    print(emp)
print("\n1.sal between 30k to 50k\n")
for emp in emps.find({"sal":{"$gt":30000,"$lte":50000}}):
    print(emp)

print("\n2. update dept name of yash\n")

emps.update_one({"Name":"Yash"},{"$set":{"Dept":"Web"}})

print("\n Dept update of yash\n")
for emp in emps.find({"Name":"Yash"}):
    print(emp)

print("\norder with sal\n")
for emp in emps.find().sort("sal",-1).limit(3):
    print(emp)

print("having higest sal")
for emp in emps.find().sort("sal",-1).limit(1):
    print(emp)

print("\nEmp from HR deptn")

for emp in emps.find({"Dept":"HR"}):
    print(emp)
print("\ndescending order of sal\n")
for emp in emps.find().sort("sal",-1):
    print(emp)

emps.delete_many({})
client.close()