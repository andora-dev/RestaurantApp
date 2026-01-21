from kivymd.app import  MDApp
from kivymd.uix.screen import Screen
from kivymd.uix.datatables import MDDataTable
from kivy.metrics import dp #density pixels
from menu_utils import MenuImporter
from kivy.core.window import Window
from kivy.lang import Builder

class RestaurantOrderDashboard(MDApp):

    __selected_product = None

    def build(self):
        Window.size = (900, 600)
        screen = Builder.load_file('restaurant_order_dashboard.kv')

        #get the box layouts
        first_box_layout = screen.ids.first_box_layout
        second_box_layout = screen.ids.second_box_layout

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
        #datatable1: menu for product selection
        menu_table = MDDataTable(
            # set the datatables size
            size_hint = (1, 1),
            padding = (0, 30, 0, 0),
            # add checklist elements  to the datatable
            check = True,
            column_data = [
                # three column: id, name and price
                ("Id", dp(20)),
                ("Name", dp(20)),
                ("Price", dp(20)),
                ("Quantity", dp(20)),
                ("Size", dp(20))
            ],
            row_data = table_row_data,
            rows_num = 10
        )
        #datatable2: menu for ordered product 
        order_table = MDDataTable(
            # set the datatables size
            size_hint = (1, 1),
            padding = (0,30,0,0),
            # add checklist elements  to the datatable
            check = True,
            column_data = [
                # three column: id, name and price
                ("Id", dp(20)),
                ("Name", dp(20)),
                ("Price", dp(20)),
                ("Quantity", dp(20)),
                ("Size", dp(20))

            ],
            row_data = [],
            rows_num = 10
        )

        first_box_layout.add_widget(menu_table)
        second_box_layout.add_widget(order_table)
        return screen
RestaurantOrderDashboard().run()
