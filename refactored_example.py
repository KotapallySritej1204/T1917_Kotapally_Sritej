import csv

# Named constants for thresholds and coefficients
SCORE_BASE = 100
RPM_COEFF = 1/100
LOAD_COEFF = 0.5
TEMP_BASE = 90
TEMP_COEFF = 2
SEVERE_STRESS_THRESHOLD = 40

class Diagnostic:
    VALID_TYPES = {"RPM", "EngineLoad", "CoolantTemp"}
    def __init__(self, car_id, diag_type, value):
        self.id = car_id
        if diag_type not in self.VALID_TYPES:
            raise ValueError(f"Invalid diagnostic type: {diag_type}")
        self.type = diag_type
        try:
            self.value = float(value)
        except Exception:
            raise ValueError(f"Invalid value for {diag_type}: {value}")

class Car:
    def __init__(self, car_id):
        self.id = car_id
        self.diagnostics = {}
    def add_diagnostic(self, diagnostic):
        self.diagnostics[diagnostic.type] = diagnostic
    def has_all_diagnostics(self):
        return all(t in Diagnostic.VALID_TYPES for t in self.diagnostics)
    def performance_score(self):
        try:
            rpm = self.diagnostics["RPM"].value
            load = self.diagnostics["EngineLoad"].value
            temp = self.diagnostics["CoolantTemp"].value
        except KeyError as e:
            raise ValueError(f"Missing diagnostic: {e.args[0]}")
        score = SCORE_BASE - (rpm * RPM_COEFF + load * LOAD_COEFF + (temp - TEMP_BASE) * TEMP_COEFF)
        return score

class GarageMonitor:
    def __init__(self):
        self.cars = {}
    def add_car(self, car):
        self.cars[car.id] = car
    def all_cars(self):
        return list(self.cars.values())
    def print_scores_and_alerts(self):
        for car in self.all_cars():
            print(f"Car {car.id}", end=' ')
            if not car.has_all_diagnostics():
                print("Sensor Failure Detected")
                continue
            try:
                score = car.performance_score()
                print(f"score={score}")
                if score < SEVERE_STRESS_THRESHOLD:
                    print("ALERT")
            except Exception as e:
                print(f"Error: {e}")

def load_cars_from_csv(filename):
    cars = {}
    try:
        with open(filename, newline='') as csvfile:
            reader = csv.reader(csvfile)
            rows = list(reader)
            if not rows:
                raise Exception("CSV file is empty.")
            for row_num, row in enumerate(rows, 1):
                if len(row) != 3:
                    print(f"Malformed row {row_num}: {row}")
                    continue
                car_id, diag_type, value = row
                try:
                    diag = Diagnostic(car_id, diag_type, value)
                except Exception as e:
                    print(f"Row {row_num} error: {e}")
                    continue
                if car_id not in cars:
                    cars[car_id] = Car(car_id)
                cars[car_id].add_diagnostic(diag)
    except FileNotFoundError:
        print(f"File '{filename}' not found.")
        return {}
    except Exception as e:
        print(f"Error: {e}")
        return {}
    return cars

def main():
    filename = "car_diagnostics.csv"
    cars = load_cars_from_csv(filename)
    monitor = GarageMonitor()
    for car in cars.values():
        monitor.add_car(car)
    monitor.print_scores_and_alerts()

if __name__ == "__main__":
    main()
