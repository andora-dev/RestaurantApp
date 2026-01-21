from kivymd.app import  MDApp
from kivymd.uix.datatables import MDDataTable
from kivy.metrics import dp #density pixels
from menu_utils import MenuImporter
from kivy.core.window import Window
from kivy.lang import Builder

#create a class for working with graphical user interfaces in Kivy
class RestaurantAppGUI(MDApp):

    __selected_product = None

    def build(self):
        #create a screen object to show ui elements
        Window.size = (900,700)
        #screen = Screen()
        screen = Builder.load_file('restaurant_app_gui.kv')

        #prepare menu data by menu importer
        menu_importer = MenuImporter()
        menu = menu_importer.import_menu('menu-list.csv')

        #prepare table row data for datatable
        # list function_ convert menu item (dict) to a product list
        product_list = list(menu.get_menu_items().values())
        table_row_data = []
        # add product information to table row data for each product
        for product in product_list:
            table_row_data.append((product.get_product_id(), product.get_name(), product.get_price()))

        menu_table = MDDataTable(
            pos_hint = {'center_x': 0.5, 'center_y': 0.5},
            # set the datatables size
            size_hint = {0.9, 0.8},
            # add checklist elements  to the datatable
            check = True,
            column_data = [
                # three column: id, name and price
                ("Id", dp(30)),
                ("Name", dp(75)),
                ("Price", dp(30))
            ],
           # row_data = [
           #     ("1", "Pizza", "6.5 Euro"),
           #     ("3", "Hamburger", "5.5 Euro"),
           #     ("3", "Sandwich", "3.5 Euro"),
           # ]
           # assign table row data to the datatable row data attribute 
           row_data = table_row_data,
           # set  the numbers of rows that the datatable will show
           rows_num = 10
        )

        # bind the  checked method to the datatable for checklist selection actions
        menu_table.bind(on_check_press=self.checked)
        menu_table.bind(on_row_press=self.on_row_press)

        # add menu datatable to screen
        #screen.add_widget(menu_table)

        # add the menu dataTable to kivy file screen
        screen.children[0].add_widget(menu_table)
        return screen
    
    # create checked method to react on checklist selection
    # instance_table: datatable object
    # current_row: the current row the user selected
    def checked(self, instance_table, current_row):
        print(current_row)

    def on_row_press(self, instance_table, instance_row):
        row_number = int(instance_row.index/len(instance_table.column_data))
        self.__selected_product = instance_table.row_data[row_number]

        self.get_text_fields_box_layout().children[2].text = str(self.__selected_product[0])     
        self.get_text_fields_box_layout().children[1].text = str(self.__selected_product[1])
        self.get_text_fields_box_layout().children[0].text = str(self.__selected_product[2])
    
    def get_text_fields_box_layout(self):
        md_card = self.root.children[0]
        general_box_layout = md_card.children[1]
        text_field_box_layout = general_box_layout.children[1]
        return text_field_box_layout
    
    def add_product(self):
        id = self.get_text_fields_box_layout().children[2].text
        name = self.get_text_fields_box_layout().children[1].text
        price = self.get_text_fields_box_layout().children[0].text
        self.get_menu_datatable_widget().row_data.append([id, name, price])

    def update_product(self):
        id = int(self.get_text_fields_box_layout().children[2].text)
        name = self.get_text_fields_box_layout().children[1].text
        price = float(self.get_text_fields_box_layout().children[0].text)
        updated_row_data = (id, name, price)
    
        row_data = self.get_menu_datatable_widget().row_data
        index = row_data.index(self.__selected_product)
        row_data[index] = updated_row_data
         
        self.clear_input_fields()

    def delete_product(self):
        table_data = self.get_menu_datatable_widget().row_data
        table_data.remove(self.__selected_product)
        
    def get_menu_datatable_widget(self):
        md_card = self.root.children[0]
        menu_table = md_card.children[0]
        return menu_table
    
    def clear_input_fields(self):
        self.get_text_fields_box_layout().children[0].text = ''
        self.get_text_fields_box_layout().children[1].text = ''
        self.get_text_fields_box_layout().children[2].text = ''
# start MDAPpp (RestaurantAppGUI)
RestaurantAppGUI().run() 
