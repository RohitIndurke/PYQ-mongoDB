from pymongo import MongoClient

client = MongoClient("mongodb://127.0.0.1:27017/")

db = client["pyq"]
vehicles = db["car"]

# Create a Vehicle collection and perform the following operations.

# Q1. Insert 5 vehicle records
data = [
    {"VehicleID": 1, "Model": "SUV", "Type": "Petrol", "Price": 20000, "Mileage": 30},
    {"VehicleID": 2, "Model": "BIG", "Type": "Diesel", "Price": 14000, "Mileage": 40},
    {"VehicleID": 3, "Model": "MINI", "Type": "Petrol", "Price": 20000, "Mileage": 33},
    {"VehicleID": 4, "Model": "Sedan", "Type": "Electric", "Price": 29000, "Mileage": 45},
    {"VehicleID": 5, "Model": "SUV", "Type": "Petrol", "Price": 15000, "Mileage": 10},
]

vehicles.insert_many(data)

# Q2. Display vehicles with price between 20000 and 50000
print("Q2. Vehicles with price between 20000 and 50000:")
for car in vehicles.find({"Price": {"$gt": 20000, "$lt": 50000}}):
    print(car)

# Q3. Update mileage of VehicleID 2 to 45
print("\nQ3. After updating mileage of VehicleID 2:")
vehicles.update_one({"VehicleID": 2}, {"$set": {"Mileage": 45}})
for car in vehicles.find({"VehicleID": 2}):
    print(car)

# Q4. Display top 3 vehicles by price
print("\nQ4. Top 3 vehicles by price:")
for car in vehicles.find().sort("Price", -1).limit(3):
    print(car)

# Q5. Display all SUV cars
print("\nQ5. All SUV cars:")
for car in vehicles.find({"Model": "SUV"}):
    print(car)

# Q6. Display vehicles in descending order of price
print("\nQ6. Vehicles in descending order of price:")
for car in vehicles.find().sort("Price", -1):
    print(car)

vehicles.delete_many({})
client.close()