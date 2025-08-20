# Car Diagnostics System

## Introduction
This project is a Python-based car diagnostics system designed to process and analyze car sensor data from CSV files. It computes a performance score for each car, detects severe engine stress, identifies missing sensor data, and provides alerts for potential driver abuse or engine issues. The system is modular, with clear separation of concerns across classes for diagnostics, cars, and garage monitoring.

## Explanation of Classes/Functions

### Diagnostic (diagnostic.py)
Represents a single diagnostic reading for a car.
- **Attributes:**
  - `id`: Car identifier
  - `type`: Diagnostic type (`RPM`, `EngineLoad`, `CoolantTemp`)
  - `value`: Numeric value of the diagnostic
- **Constructor:**
  - Validates type and value

### Car (car.py)
Represents a car and its diagnostics.
- **Attributes:**
  - `id`: Car identifier
  - `diagnostics`: Dictionary of diagnostic type to Diagnostic object
- **Methods:**
  - `add_diagnostic(diagnostic)`: Adds a Diagnostic object
  - `performance_score()`: Computes the car's performance score using the formula:
    
    `score = 100 - (rpm/100 + EngineLoad*0.5 + (CoolantTemp-90)*2)`
  - `has_all_diagnostics()`: Checks if all required diagnostics are present

### GarageMonitor (garage_monitor.py)
Manages multiple cars and checks for issues.
- **Attributes:**
  - `cars`: Dictionary of car id to Car object
- **Methods:**
  - `add_car(car)`: Adds a Car object
  - `get_car(car_id)`: Retrieves a Car by id
  - `check_driver_abuse(car)`: Returns list of driver abuse alerts (e.g., high RPM, high Engine Load)
  - `check_engine_issues(car)`: Returns list of engine issue alerts (e.g., high coolant temperature)
  - `all_cars()`: Returns all Car objects

### main.py
Handles loading data, running diagnostics, and printing results.
- **Functions:**
  - `load_cars_from_csv(filename)`: Loads car diagnostics from a CSV file, returns cars and errors, raises Exception if file is empty
  - `main()`: Loads data, computes scores, prints alerts and errors

## Sample Input/Output

### Sample CSV Input (`car_diagnostics.csv`)
```
Car1,RPM,6500
Car1,CoolantTemp,120
Car1,EngineLoad,95
Car2,RPM,3000
Car2,CoolantTemp,95
Car2,EngineLoad,50
Car3,RPM,7000
Car3,CoolantTemp,130
Car3,EngineLoad,99
Car4,RPM,2500
Car4,CoolantTemp,85
Car4,EngineLoad,40
Car5,RPM,4000
Car5,CoolantTemp,100
```

### Example Output
```
Car: Car1
  Performance Score: -72.50
  Alert: Severe Engine Stress
  Driver Abuse Detected: High RPM, High Engine Load
  Engine Issues: High Coolant Temperature
Car: Car2
  Performance Score: 60.00
Car: Car3
  Performance Score: -117.50
  Alert: Severe Engine Stress
  Driver Abuse Detected: High RPM, High Engine Load
  Engine Issues: High Coolant Temperature
Car: Car4
  Performance Score: 72.50
Car: Car5
  Alert: Sensor Failure Detected

Errors encountered during loading:
  Malformed row 15: ['']
```

## Usage Instructions
1. Place your diagnostic data in a CSV file named `car_diagnostics.csv` in the project directory.
2. Run the main program:
   ```
   python main.py
   ```
3. Review the output for each car's performance score and any alerts.

## Testing
Unit tests are provided in `test_car_diagnostics.py` and can be run with:
```
pytest -s sritej/test_car_diagnostics.py
```
