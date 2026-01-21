#imports here
from abc import ABC, abstractmethod 
from order_utils import OrderAmount
from base_enums import OrderItemSize
from custom_exception import InvalidOrderItemSize

#create abstract order calculator , with offers abstract methods

class AbstractOrderCalculator(ABC):

    # Metoda per Cmim total
    # Metoda per TVSH
    # MEtoda TVSH + Cmimi baze + cmimi total

    def calculate_total_order_amount(self, order):
        order_items = order.get_order_items()
        total_order_amount = 0.0

        # product --> 0
        # product --> 1
        # product --> 2
        # product --> 3

        for order_item in order_items:
            total_order_amount += self.calculate_order_item_price(order_item)

        return total_order_amount
    
    def calculate_order_item_price(self, order_item):

            size_rate_amount = self._get_size_rate_amount(order_item.get_order_item_size())

            product = order_item.get_product()
            total_order_item_price_single = product.get_price() * size_rate_amount
            order_item.set_order_item_price(total_order_item_price_single)

            return total_order_item_price_single * order_item.get_quantity()

    #TODO create here get_vat_rate for decimal calculation
    def get_vat_rate(self, decimal):
        if decimal == True:
            return self._get_vat_rate()
        else:
            return self._get_vat_rate() * 100

    #SHIFT + ALT + H --> show references
    def calculate_total_order_amount_vat(self, total_order_amount):
        return total_order_amount * self._get_vat_rate()
    
    def calculate_order_amount(self, order):
        total_order_amount = self.calculate_total_order_amount(order)
        total_order_amount_vat = self.calculate_total_order_amount_vat(total_order_amount)
        total_order_amount_with_vat = total_order_amount + total_order_amount_vat

        order_amount = OrderAmount(total_order_amount, total_order_amount_vat, total_order_amount_with_vat)
        return order_amount
    
    #create abstract methods
    @abstractmethod
    def _get_vat_rate(self):
        pass

    @abstractmethod
    def _get_size_rate_amount(self, order_item_size):
        pass

class OrderCalculatorKS(AbstractOrderCalculator):

    def __init__(self):
        # VAT in Kosova (18%)
        self.__VAT_RATE = 0.18

    def _get_vat_rate(self):
        return self.__VAT_RATE
    
    def _get_size_rate_amount(self, order_item_size):
        match order_item_size:
            case OrderItemSize.SMALL:
                #30% zbritje for SMALL size
                return 0.7
            case OrderItemSize.MEDIUM:
                # cmimi standard
                return 1
            case OrderItemSize.LARGE:
                #20%
                return 1.2
            case OrderItemSize.XXL:
                #25%
                return 1.25
            case _:
                #change print to a custum exception
                raise InvalidOrderItemSize("No valid order item size: " + order_item_size)
        
                
                
            
class OrderCalculatorGER(AbstractOrderCalculator):
  
   #define final constant variable for VAT rate 
    __VAT_RATE = 0.19
   
    def _get_vat_rate(self):
        return self.__VAT_RATE
    
    def _get_size_rate_amount(self, order_item_size):
        match order_item_size:
            case OrderItemSize.SMALL:
                #20% zbritje for SMALL size
                return 0.8
            case OrderItemSize.MEDIUM:
                # cmimi standard
                return 1
            case OrderItemSize.LARGE:
                #25%
                return 1.25
            case OrderItemSize.XXL:
                #30%
                return 1.3
            case _:
                raise InvalidOrderItemSize("No valid order item size: " + str(order_item_size))
            
        
                