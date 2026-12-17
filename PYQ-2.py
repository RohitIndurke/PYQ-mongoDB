from pymongo import MongoClient

client = MongoClient("mongodb://127.0.0.1:27017/")

db = client["pyq"]
emps = db["Employee"]

# Create an Employee collection and perform the following operations.

# Q1. Insert 5 employee records
data = [
    {"Emp_id": 101, "Name": "Rohit", "Dept": "CS", "Salary": 40000, "Exp": 15},
    {"Emp_id": 102, "Name": "Shiv", "Dept": "CA", "Salary": 50000, "Exp": 6},
    {"Emp_id": 103, "Name": "Atharv", "Dept": "Bank", "Salary": 90000, "Exp": 25},
    {"Emp_id": 104, "Name": "Omsai", "Dept": "HR", "Salary": 40000, "Exp": 7},
    {"Emp_id": 105, "Name": "Yash", "Dept": "CORE", "Salary": 27000, "Exp": 5},
]
emps.insert_many(data)

print("Q1. All employee records:")
for emp in emps.find():
    print(emp)

# Q2. Display employees with salary between 30000 and 50000
print("\nQ2. Employees with salary between 30000 and 50000:")
for emp in emps.find({"Salary": {"$gt": 30000, "$lte": 50000}}):
    print(emp)

# Q3. Update the department of Yash
print("\nQ3. Update department of Yash to Web:")
emps.update_one({"Name": "Yash"}, {"$set": {"Dept": "Web"}})
for emp in emps.find({"Name": "Yash"}):
    print(emp)

# Q4. Display top 3 highest paid employees
print("\nQ4. Top 3 highest paid employees:")
for emp in emps.find().sort("Salary", -1).limit(3):
    print(emp)

# Q5. Display the highest paid employee
print("\nQ5. Highest paid employee:")
for emp in emps.find().sort("Salary", -1).limit(1):
    print(emp)

# Q6. Display employees from HR department
print("\nQ6. Employees from HR department:")
for emp in emps.find({"Dept": "HR"}):
    print(emp)

# Q7. Display employees in descending order of salary
print("\nQ7. Employees in descending order of salary:")
for emp in emps.find().sort("Salary", -1):
    print(emp)

emps.delete_many({})
client.close()