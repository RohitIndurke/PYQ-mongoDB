use pyq

db.createCollection("car")

// Q1. Insert 5 vehicle records
db.car.insertMany([
    {VehicleID: 1, Model: "SUV", Type: "Petrol", Price: 20000, Mileage: 30},
    {VehicleID: 2, Model: "BIG", Type: "Diesel", Price: 14000, Mileage: 40},
    {VehicleID: 3, Model: "MINI", Type: "Petrol", Price: 20000, Mileage: 33},
    {VehicleID: 4, Model: "Sedan", Type: "Electric", Price: 29000, Mileage: 45},
    {VehicleID: 5, Model: "SUV", Type: "Petrol", Price: 15000, Mileage: 10}
])

// Display all vehicles
db.car.find()

// Q2. Display vehicles with price between 20000 and 50000
db.car.find({Price: {$gt: 20000, $lt: 50000}})

// Q3. Update mileage of VehicleID 2 to 45
db.car.updateOne(
    {VehicleID: 2},
    {$set: {Mileage: 45}}
)

// Display updated vehicle
db.car.find({VehicleID: 2})

// Q4. Display top 3 vehicles by price
db.car.find().sort({Price: -1}).limit(3)

// Q5. Display all SUV cars
db.car.find({Model: "SUV"})

// Q6. Display vehicles in descending order of price
db.car.find().sort({Price: -1})

// Delete all vehicle records
// db.car.deleteMany({})