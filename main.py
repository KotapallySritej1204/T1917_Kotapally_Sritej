import csv
from diagnostic import Diagnostic
from car import Car
from garage_monitor import GarageMonitor
import threading
import time
import random

CSV_FILE = "car_diagnostics.csv"

# --- Real-time simulation helpers ---
def random_diagnostic_value(diag_type):
    if diag_type == "RPM":
        return random.uniform(1000, 8000)
    elif diag_type == "EngineLoad":
        return random.uniform(10, 100)
    elif diag_type == "CoolantTemp":
        return random.uniform(70, 130)
    return 0

def update_car_diagnostics(car, stop_event, interval=0.01):
    """Thread target: periodically update all diagnostics for a car until stop_event is set."""
    while not stop_event.is_set():
        for diag_type in Diagnostic.VALID_TYPES:
            value = random_diagnostic_value(diag_type)
            car.add_diagnostic(Diagnostic(car.id, diag_type, value))
        time.sleep(interval)

def simulate_updates_single_threaded(cars, duration=1.0, interval=0.01):
    """Single-threaded: update all cars in a loop for the given duration."""
    start = time.time()
    end = start + duration
    while time.time() < end:
        for car in cars:
            for diag_type in Diagnostic.VALID_TYPES:
                value = random_diagnostic_value(diag_type)
                car.add_diagnostic(Diagnostic(car.id, diag_type, value))
        time.sleep(interval)

def aggregate_scores_threadsafe(monitor):
    return monitor.aggregate_scores()

def simulate_updates_multithreaded(cars, monitor, duration=1.0, interval=0.01):
    stop_event = threading.Event()
    threads = []
    for car in cars:
        t = threading.Thread(target=update_car_diagnostics, args=(car, stop_event, interval))
        t.start()
        threads.append(t)
    time.sleep(duration)
    stop_event.set()
    for t in threads:
        t.join()
    # Aggregate scores after updates
    return aggregate_scores_threadsafe(monitor)

# --- CSV loading and main logic ---
def load_cars_from_csv(filename):
    cars = {}
    errors = []
    try:
        with open(filename, newline='') as csvfile:
            reader = csv.reader(csvfile)
            rows = list(reader)
            if not rows:
                raise Exception("CSV file is empty.")
            for row_num, row in enumerate(rows, 1):
                if len(row) != 3:
                    errors.append(f"Malformed row {row_num}: {row}")
                    continue
                car_id, diag_type, value = row
                try:
                    diag = Diagnostic(car_id, diag_type, value)
                except Exception as e:
                    errors.append(f"Row {row_num} error: {e}")
                    continue
                if car_id not in cars:
                    cars[car_id] = Car(car_id)
                try:
                    cars[car_id].add_diagnostic(diag)
                except Exception as e:
                    errors.append(f"Row {row_num} error: {e}")
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return {}, [f"File '{filename}' not found."]
    return cars, errors

def print_car_status_and_alerts(monitor, errors):
    for car in monitor.all_cars():
        print(f"Car: {car.id}")
        if not car.has_all_diagnostics():
            print("  Alert: Sensor Failure Detected")
            continue
        try:
            score = car.performance_score()
            print(f"  Performance Score: {score:.2f}")
            if score < 40:
                print("  Alert: Severe Engine Stress")
        except Exception as e:
            print(f"  Error computing score: {e}")
            continue
        abuse = monitor.check_driver_abuse(car)
        if abuse:
            print(f"  Driver Abuse Detected: {', '.join(abuse)}")
        issues = monitor.check_engine_issues(car)
        if issues:
            print(f"  Engine Issues: {', '.join(issues)}")
    if errors:
        print("\nErrors encountered during loading:")
        for err in errors:
            print(f"  {err}")

def main():
    # --- Print original per-car status/alerts ---
    cars_dict, errors = load_cars_from_csv(CSV_FILE)
    monitor = GarageMonitor()
    for car in cars_dict.values():
        monitor.add_car(car)
    print("\n--- Car Status and Alerts (Original Output) ---")
    print_car_status_and_alerts(monitor, errors)

    cars = list(monitor.all_cars())

    print("\n--- Single-threaded update/aggregation ---")
    start = time.time()
    simulate_updates_single_threaded(cars, duration=1.0, interval=0.01)
    scores_single = aggregate_scores_threadsafe(monitor)
    t_single = time.time() - start
    print(f"Single-threaded: {len(scores_single)} cars, aggregation took {t_single:.4f} seconds")

    print("\n--- Multi-threaded update/aggregation ---")
    # Reload cars for a fair comparison
    cars_dict, errors = load_cars_from_csv(CSV_FILE)
    monitor = GarageMonitor()
    for car in cars_dict.values():
        monitor.add_car(car)
    cars = list(monitor.all_cars())
    start = time.time()
    scores_multi = simulate_updates_multithreaded(cars, monitor, duration=1.0, interval=0.01)
    t_multi = time.time() - start
    print(f"Multi-threaded: {len(scores_multi)} cars, aggregation took {t_multi:.4f} seconds")

    print("\n--- Timing Results ---")
    print(f"Single-threaded time: {t_single:.4f} seconds")
    print(f"Multi-threaded time: {t_multi:.4f} seconds")
    if t_multi < t_single:
        print("Multi-threaded execution was faster.")
    else:
        print("Single-threaded execution was faster or similar (may depend on GIL and workload).")
    print("\n--- Discussion ---")
    print("Threading can improve performance for I/O-bound or waiting tasks, but for CPU-bound tasks in Python, the GIL may limit speedup. Here, threading allows concurrent updates, but aggregation is still serialized. For true parallelism, multiprocessing would be needed.")

if __name__ == "__main__":
    main()
