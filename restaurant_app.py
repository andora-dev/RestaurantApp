from base_model import Restaurant, Client, Menu
from order_utils import OrderPrinter, OrderManager
from menu_utils import MenuPrinter, MenuImporter
from location_utils import LocationManager
from calculater_utils import OrderCalculatorFactory
from custom_exception import InvalidOrderItemSize
from base_enums import Location, ApplicationMode
from application_utils import ApplicationModeMenager

class RestaurantApp:

     #create constructor
     def __init__(self) -> None:
          self.__current_location = None
          self.__file_path = 'menu-list.csv'
          self.__from_file = True


     def start(self):
          # get location from location parameter using static method
         #self.__current_location = LocationManager.get_location_from_string(location_as_string)
          self.__current_location = self.get_current_location()
          application_mode = self.get_application_mode() 

          self.__execute_application_mode(application_mode)


     def __execute_application_mode(self, application_mode):

          # exception handling = try = except
          try:
               match application_mode:
                    case ApplicationMode.ORDER:
                         self.run_order_process()

                    case ApplicationMode.TABLE_RESERVATION:
                         self.run_table_reservation()

                    case _:
                    # change this print to an exception by using exception
                    #print("No valid application mode is selected!")
                         raise Exception("No valid application is selected!")
          except InvalidOrderItemSize:
               print("The order item size couldn`t determined, so the application can't proceed further.")

     def get_current_location(self):
          print("Please select a location (type number):")
          #alternative approach of printing location options
          #location_options = "".join([str(location_option_value) + ". " + location_options_name + "\n" for location_option in Location])
          for location in Location:
               print(str(location.value) + ". " + location.name)

          #get location from user imput = use python input method from standard library
          location_id_input = input()

          try:
               location_id = int(location_id_input)
          except ValueError:
               raise Exception("Please provide the location by selecting the number.")

          location = LocationManager.get_location_from_id(location_id)

          return location
     
     def get_application_mode(self):
          print("Please select an application mode (type_number):")
          application_mode_options = "".join([str(application_mode.value) + ". " + application_mode.name + "\n" for application_mode in ApplicationMode])
          print(application_mode_options)

          application_mode_input_id = int(input())
          application_mode = ApplicationModeMenager.get_application_mode_from_id(application_mode_input_id)

          return application_mode

     def run_order_process(self):
          restaurant = Restaurant("XYZ", "123 Street")

          client = Client("Andora Berisha", "+348323423")
          menu = None
          if self.__from_file:
               #use Pizza menu (from csv file)
               menu_importer = MenuImporter()
               menu = menu_importer.import_menu(self.__file_path)
          else:
               #use mixed menu from code 
               menu = Menu(False)

          menuprinter = MenuPrinter()
          menuprinter.print_menu(menu)

          order_manager = OrderManager()

          order = order_manager.create_order(menu)
          order_manager.get_orders().append(order) 

          # How to know which calculator to take?
          self.__calculate_and_print_order_details(restaurant, client, order)

          #order_calculator = OrderCalculator()

     def __calculate_and_print_order_details(self, restaurant, client, order):
          order_calculator = self.get_order_calculator()
          order_amount = order_calculator.calculate_order_amount(order)

          order_printer = OrderPrinter()
          #modify parameters by adding vat rate
          order_printer.print_order_info(restaurant, client, order, order_amount, order_calculator.get_vat_rate(False))
          
     def get_order_calculator(self):
          #dynamic loading of appropriate calculator based on the selected location
          return OrderCalculatorFactory.get_order_calculator_by_location(self.__current_location)
     
     def run_table_reservation(self):
          print("Table reservation complited succsesfully. ")

restaurant_app = RestaurantApp()
restaurant_app.start()