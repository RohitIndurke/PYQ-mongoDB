from pymongo import MongoClient

client = MongoClient("mongodb://127.0.0.1:27017/")

db = client["pyq"]
vehicles = db["car"]



data = [{"VehiclelD":1,"Model":"SUV","Type":"Petrol","Price":20000,"Mileage":30},
        {"VehiclelD":2,"Model":"BIG","Type":"Desel","Price":14000,"Mileage":40},
        {"VehiclelD":3,"Model":"MINI","Type":"Petrol","Price":20000,"Mileage":33},
        {"VehiclelD":4,"Model":"Sedan","Type":"Eletric","Price":29000,"Mileage":45},
        {"VehiclelD":5,"Model":"SUV","Type":"Petrol","Price":15000,"Mileage":10},]

vehicles.insert_many(data)

for std in vehicles.find({"Price":{"$gt":20000 , "$lt":50000}}):
    print(std)

print("After updateitng valude of id 2")
vehicles.update_one({"VehiclelD":2},{"$set":{"Mileage":45}})

for i in vehicles.find({"VehiclelD":2}):
    print(i)

print("top 3 vehicales according to price \n")

for i in vehicles.find().sort("Price",-1).limit(3):
    print(i)

print("\nAll suv cars\n")
for i in vehicles.find({"Model":"SUV"}):
    print(i)
print("\nDesending order on price \n")

for i in vehicles.find().sort("Price",-1):
    print(i)

vehicles.delete_many({})
client.close()