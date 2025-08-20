##\
# @class Diagnostic
# @brief Represents a single diagnostic reading for a car.
#
# @var Diagnostic::id
# Car identifier.
# @var Diagnostic::type
# Diagnostic type (RPM, EngineLoad, CoolantTemp).
# @var Diagnostic::value
# Numeric value of the diagnostic.
class Diagnostic:
    VALID_TYPES = {"RPM", "EngineLoad", "CoolantTemp"}

    ##
    # @brief Constructor. Validates type and value.
    # @param car_id Car identifier
    # @param diag_type Diagnostic type
    # @param value Numeric value
    def __init__(self, car_id, diag_type, value):
        self.id = car_id
        if diag_type not in self.VALID_TYPES:
            raise ValueError(f"Invalid diagnostic type: {diag_type}. Must be one of {self.VALID_TYPES}")
        self.type = diag_type
        try:
            self.value = float(value)
        except (ValueError, TypeError):
            raise ValueError(f"Invalid value for {diag_type}: {value}. Must be a number.")

    ##
    # @brief String representation for debugging.
    def __repr__(self):
        return f"Diagnostic(id={self.id}, type={self.type}, value={self.value})"
