use db

db.createCollection("Employee")

// Q1. Insert 5 employee records
db.Employee.insertMany([
    {Emp_id: 101, Name: "Rohit", Dept: "CS", Salary: 40000, Exp: 15},
    {Emp_id: 102, Name: "Shiv", Dept: "CA", Salary: 50000, Exp: 6},
    {Emp_id: 103, Name: "Atharv", Dept: "Bank", Salary: 90000, Exp: 25},
    {Emp_id: 104, Name: "Omsai", Dept: "HR", Salary: 40000, Exp: 7},
    {Emp_id: 105, Name: "Yash", Dept: "CORE", Salary: 27000, Exp: 5}
])

// Display all employees
db.Employee.find()

// Q2. Display employees with salary between 30000 and 50000
db.Employee.find({Salary: {$gte: 30000, $lte: 50000}})

// Q3. Update department of Yash to Web
db.Employee.updateOne(
    {Name: "Yash"},
    {$set: {Dept: "Web"}}
)

// Q4. Display top 3 highest-paid employees
db.Employee.find().sort({Salary: -1}).limit(3)

// Q5. Display highest-paid employee
db.Employee.find().sort({Salary: -1}).limit(1)

// Q6. Display employees from HR department
db.Employee.find({Dept: "HR"})

// Q7. Display employees in descending order of salary
db.Employee.find().sort({Salary: -1})

// Q8. Delete all employee records
// db.Employee.deleteMany({})