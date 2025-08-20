from car import Car
import threading

##
# @class GarageMonitor
# @brief Manages multiple cars and checks for issues.
#
# @var GarageMonitor::cars
# Dictionary of car id to Car object.
class GarageMonitor:
    ##
    # @brief Constructor.
    def __init__(self):
        self.cars = {}
        self.lock = threading.Lock()

    ##
    # @brief Adds a Car object (thread-safe).
    # @param car Car object to add
    def add_car(self, car):
        if not isinstance(car, Car):
            raise ValueError("Only Car objects can be added.")
        with self.lock:
            self.cars[car.id] = car

    ##
    # @brief Retrieves a Car by id (thread-safe).
    # @param car_id Car identifier
    # @return Car object or None
    def get_car(self, car_id):
        with self.lock:
            return self.cars.get(car_id)

    ##
    # @brief Returns list of driver abuse alerts (e.g., high RPM, high Engine Load).
    # @param car Car object
    # @return List of abuse alerts
    def check_driver_abuse(self, car):
        abuse = []
        if "RPM" in car.diagnostics and car.diagnostics["RPM"].value > 6000:
            abuse.append("High RPM")
        if "EngineLoad" in car.diagnostics and car.diagnostics["EngineLoad"].value > 90:
            abuse.append("High Engine Load")
        return abuse

    ##
    # @brief Returns list of engine issue alerts (e.g., high coolant temperature).
    # @param car Car object
    # @return List of engine issue alerts
    def check_engine_issues(self, car):
        issues = []
        if "CoolantTemp" in car.diagnostics and car.diagnostics["CoolantTemp"].value > 110:
            issues.append("High Coolant Temperature")
        return issues

    ##
    # @brief Returns all Car objects (thread-safe).
    # @return List of Car objects
    def all_cars(self):
        with self.lock:
            return list(self.cars.values())

    ##
    # @brief Aggregates performance scores for all cars (thread-safe).
    # @return List of scores
    def aggregate_scores(self):
        with self.lock:
            return [car.performance_score() for car in self.cars.values() if car.has_all_diagnostics()]
