from diagnostic import Diagnostic
import threading

##
# @class Car
# @brief Represents a car and its diagnostics.
#
# @var Car::id
# Car identifier.
# @var Car::diagnostics
# Dictionary of diagnostic type to Diagnostic object.
class Car:
    ##
    # @brief Constructor.
    # @param car_id Car identifier
    def __init__(self, car_id):
        self.id = car_id
        self.diagnostics = {}
        self.lock = threading.Lock()

    ##
    # @brief Adds or updates a Diagnostic object (thread-safe).
    # @param diagnostic Diagnostic object to add
    def add_diagnostic(self, diagnostic):
        if not isinstance(diagnostic, Diagnostic):
            raise ValueError("Only Diagnostic objects can be added.")
        with self.lock:
            self.diagnostics[diagnostic.type] = diagnostic

    ##
    # @brief Computes the car's performance score (thread-safe).
    # @return Performance score as float
    def performance_score(self):
        with self.lock:
            try:
                rpm = self.diagnostics["RPM"].value
                engine_load = self.diagnostics["EngineLoad"].value
                coolant_temp = self.diagnostics["CoolantTemp"].value
            except KeyError as e:
                missing = e.args[0]
                raise ValueError(f"Missing diagnostic: {missing}")
            score = 100 - (rpm/100 + engine_load*0.5 + (coolant_temp-90)*2)
            return score

    ##
    # @brief Checks if all required diagnostics are present (thread-safe).
    # @return True if all diagnostics are present, False otherwise
    def has_all_diagnostics(self):
        with self.lock:
            return all(t in self.diagnostics for t in Diagnostic.VALID_TYPES)

    ##
    # @brief String representation for debugging.
    def __repr__(self):
        return f"Car(id={self.id}, diagnostics={self.diagnostics})"
