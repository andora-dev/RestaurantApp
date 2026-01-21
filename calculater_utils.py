from base_enums import Location
from order_calculators import OrderCalculatorKS, OrderCalculatorGER
#crate an implementation by using the factory pattern in determine
# the appropriate calculator based on the selected location
class OrderCalculatorFactory:


    @staticmethod
    def get_order_calculator_by_location(location):
        match(location):
            case Location.KOSOVA:
                return OrderCalculatorKS()
            case Location.GERMANY:
                return OrderCalculatorGER()
            case _:
                #print("Current location is invalid. OrderCalculator could not be determined.")
                raise Exception("Current location is invalid. OrderCalculator could not be determined.")