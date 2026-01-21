from enum import Enum

class OrderItemSize(Enum):
    SMALL = 1
    MEDIUM = 2
    LARGE = 3
    XXL = 4
    
class Location(Enum):
    KOSOVA = 1
    GERMANY = 2

class ApplicationMode(Enum):
    ORDER = 1
    TABLE_RESERVATION = 2