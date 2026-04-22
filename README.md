#  FareCalc - CityCab Travel Optimizer

A Python script that calculates ride fares for a ride-sharing startup
based on distance, vehicle type, and surge pricing during peak hours.

Built as part of the **Virtusa Pre-Training Internship Mini Project**.

---

##  Features

-  Supports 3 vehicle types — Economy, Premium, SUV
-  Auto-detects peak hours (5 PM – 8 PM) and applies 1.5x surge
-  Input validation for distance, vehicle type, and hour
-  Prints a formatted price receipt after every calculation
-  Loops until the user decides to exit

---

##  Project Structure

```
farecalc/
│
└── farecalc.py       # Single script — everything in one file
```

---

##  How to Run

```bash
python farecalc.py
```

### Sample Output

```

     Welcome to CityCab FareCalc  


--- New Ride Estimate ---
Enter distance (km): 12
Available vehicles: Economy, Premium, SUV
Enter vehicle type: Premium
Enter current hour (0-23): 18

         CityCab - Price Receipt  

  Vehicle Type   : Premium
  Distance       : 12.0 km
  Rate per km    : ₹18
  Base Fare      : ₹216.00
  Surge Pricing  : YES (1.5x — Peak Hours)
  Surge Added    : ₹108.00
------------------------------------------
  TOTAL FARE     : ₹324.00
==========================================
```

---

##  Python Concepts Used

| Concept | Where Used |
|---|---|
| Dictionary | `vehicle_rates` storing rates per km |
| Function | `calculate_fare()`, `print_receipt()` |
| while loop | Retry until valid input / another ride |
| if-else | Surge pricing logic, vehicle validation |
| try-except | Handling invalid number inputs |
| f-strings | Formatted receipt output |
| `__main__` guard | Proper script entry point |

---

##  What I Learned

- Using dictionaries for structured data mapping
- Writing reusable functions with parameters and return values
- Handling user input errors gracefully with try-except
- Applying conditional pricing logic (surge multiplier)
- Building a loop-based CLI that runs until user exits
