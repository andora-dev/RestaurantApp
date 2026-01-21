from base_model import Order, Product, OrderItem
from base_enums import OrderItemSize

class OrderPrinter:

    def print_order_info(self, restaurant, client, order, order_amount, vat_rate):
        self.__print_order_info_header(client)
        order_products = order.get_order_items()
        for order_product in order_products:
            self.__print_order_item_info(order_product)
        self.__print_order_info_footer(restaurant, order_amount, vat_rate)

    def __print_order_item_info(self, order_item):
        product = order_item.get_product()
        print(str(order_item.get_quantity()) + " x | " + str(product.get_product_id())
               + " . " + product.get_name() + " | " + str(order_item.get_order_item_price()) + " Euro")


    def __print_order_info_header(self, client):
        print("---------------------------------------------")
        print("Order from " + str(client.get_name()) + ": ")
        print("Contact Number " + str(client.get_phone()))
        print("---------------------------------------------")
        


    def __print_order_info_footer(self, restaurant, order_amount, vat_rate):
        print("---------------------------------------------")
        print("The total price of order is: ")
        print("SUB TOTAL: " + str(order_amount.get_total_order_amount()) + " Euro")
        print("VAT " + str(int(vat_rate)) + "%: " + str(order_amount.get_total_order_amount_vat()) + " Euro")
        print("Total: " + str(order_amount.get_total_order_amount_with_vat()) + " Euro")
        print("-----------------------------------------")
        print(restaurant.get_name() + " in " + restaurant.get_address())

       
class OrderAmount:
    def __init__(self, total_order_amount, total_order_amount_vat, total_order_amount_with_vat):
        self.__total_order_amount = total_order_amount
        self.__total_order_amount_vat = total_order_amount_vat
        self.__total_order_amount_with_vat = total_order_amount_with_vat

    def get_total_order_amount(self):
        return self.__total_order_amount
            
    def set_total_order_amount(self, total_order_amount):
        self.__total_order_amount = total_order_amount

    def get_total_order_amount_vat(self):
        return self.__total_order_amount_vat
            
    def set_total_order_amount_vat(self, total_order_amount_vat):
        self.__total_order_amount_vat = total_order_amount_vat
            
    def get_total_order_amount_with_vat(self):
        return self.__total_order_amount_with_vat
            
    def set_total_order_amount_with_vat(self, total_order_amount_with_vat):
        self.__total_order_amount_with_vat = total_order_amount_with_vat
            
            
class OrderManager:
    def __init__(self):
        self.__orders = []

        # Lista --> []
        # Tuple --> ()
        # Dictionary --> {}

    def get_orders(self):
        return self.__orders
    

    def create_order(self, menu):

        order = Order()
        
        self.add_order_item(order, menu.get_menu_items().get(100), 1, OrderItemSize.XXL)
        self.add_order_item(order, menu.get_menu_items().get(101), 1, OrderItemSize.MEDIUM)
        self.add_order_item(order, menu.get_menu_items().get(200), 2, OrderItemSize.LARGE)
        self.add_order_item(order, menu.get_menu_items().get(201), 3, OrderItemSize.SMALL)

        return order
    
    def add_order_item(self, order, product, quantity, order_item_size):
        order_item = self.create_order_item(product, order_item_size, quantity)
        order.get_order_items().append(order_item)
    
    def create_order_item(self, product, order_item_size, quantity):
        order_item = OrderItem(product, order_item_size, quantity)
        return order_item



            



        