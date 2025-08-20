import pytest
from diagnostic import Diagnostic
from car import Car
from garage_monitor import GarageMonitor
import main
import os

def test_severe_engine_stress_alert():
    car = Car("CarTest1")
    car.add_diagnostic(Diagnostic("CarTest1", "RPM", 6500))
    car.add_diagnostic(Diagnostic("CarTest1", "EngineLoad", 95))
    car.add_diagnostic(Diagnostic("CarTest1", "CoolantTemp", 120))
    score = car.performance_score()
    assert score < 40
    # Simulate main.py alert logic
    alerts = []
    if score < 40:
        alerts.append("Severe Engine Stress")
    assert "Severe Engine Stress" in alerts

def test_sensor_failure_alert():
    car = Car("CarTest2")
    car.add_diagnostic(Diagnostic("CarTest2", "RPM", 3000))
    car.add_diagnostic(Diagnostic("CarTest2", "EngineLoad", 50))
    # Missing CoolantTemp
    assert not car.has_all_diagnostics()
    # Simulate main.py alert logic
    alerts = []
    if not car.has_all_diagnostics():
        alerts.append("Sensor Failure Detected")
    assert "Sensor Failure Detected" in alerts

def test_garage_average_score():
    car1 = Car("CarA")
    car1.add_diagnostic(Diagnostic("CarA", "RPM", 2000))
    car1.add_diagnostic(Diagnostic("CarA", "EngineLoad", 40))
    car1.add_diagnostic(Diagnostic("CarA", "CoolantTemp", 90))
    car2 = Car("CarB")
    car2.add_diagnostic(Diagnostic("CarB", "RPM", 6500))
    car2.add_diagnostic(Diagnostic("CarB", "EngineLoad", 95))
    car2.add_diagnostic(Diagnostic("CarB", "CoolantTemp", 120))
    score1 = car1.performance_score()  # Should be 60
    score2 = car2.performance_score()  # Should be -72.5
    avg = (score1 + score2) / 2
    print(f"score1: {score1}, score2: {score2}, avg: {avg}")
    assert round(score1) == 60
    assert round(score2) == -72
    assert round(avg) == -6

def test_boundary_score_40():
    car = Car("CarBoundary")
    # Values that give exactly 40: rpm=4000, load=60, temp=85
    car.add_diagnostic(Diagnostic("CarBoundary", "RPM", 4000))
    car.add_diagnostic(Diagnostic("CarBoundary", "EngineLoad", 60))
    car.add_diagnostic(Diagnostic("CarBoundary", "CoolantTemp", 85))
    score = car.performance_score()
    print(f"Boundary test score: {score}")
    assert round(score) == 40
    # Simulate main.py alert logic
    alerts = []
    if score < 40:
        alerts.append("Severe Engine Stress")
    assert "Severe Engine Stress" not in alerts

def test_empty_csv_raises():
    filename = "empty_test.csv"
    with open(filename, "w") as f:
        pass
    try:
        with pytest.raises(Exception):
            main.load_cars_from_csv(filename)
    finally:
        os.remove(filename)
