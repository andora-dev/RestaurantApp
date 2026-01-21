#TODO  add imports here
import unittest
from order_calculators import AbstractOrderCalculator, OrderCalculatorKS, OrderCalculatorGER
from base_model import Menu, OrderItem, Order
from base_enums import OrderItemSize

# Mock class for testing
class OrderCalculatorMock(AbstractOrderCalculator):

    def _get_vat_rate(self):
        return 0.12
    
    def _get_size_rate_amount(self, orderItemSize):
        return 1.1

class AbstractOrderCalculatorTest(unittest.TestCase):

    #create setUp method to prepare test method
    #the mtethod setUp will be exetuted before each test method
    def setUp(self):
        self.order_calculator_mock = OrderCalculatorMock()
        self.menu = Menu()

    #create the first test method
    def test_calculate_order_item_price(self):
        #step 1: prepare test object - Test Input
        hamburger = self.menu.get_menu_items().get(100)
        order_item = OrderItem(hamburger, OrderItemSize.MEDIUM, 2)

        #step 2: execute method that should be tested on the object
        total_order_item_price = self.order_calculator_mock.calculate_order_item_price(order_item)

        #step 3: validate result with excepted values - Test Output (excepted: 9.9 Euro)
        #assertEqual(expectedvalue, actual value)
        self.assertEqual(9.9, total_order_item_price)
        # size rate amount 1.1 = hamburger 4.5 plus 10 % = 4.95
        self.assertEqual(4.95, order_item.get_order_item_price())

    def test_calculate_total_order_amount(self):
        #step 1: prepare Test Imput
        # step 1.1: prepare product / menu items
        hamburger = self.menu.get_menu_items().get(100)
        sandwich = self.menu.get_menu_items().get(102)
        coca_cola = self.menu.get_menu_items().get(200)
        ice_cream = self.menu.get_menu_items().get(300)

        #step 1.2 create order item based on products
        hamburger_order_item = OrderItem(hamburger, OrderItemSize.MEDIUM, 1)
        sandwich_order_item = OrderItem(sandwich, OrderItemSize.MEDIUM, 1)
        coca_cola_order_item = OrderItem(coca_cola, OrderItemSize.MEDIUM, 2)
        ice_cream_order_item = OrderItem(ice_cream, OrderItemSize.MEDIUM, 2)

        # step 1.3 create oreder
        order = Order()
        order.get_order_items().append(hamburger_order_item)
        order.get_order_items().append(sandwich_order_item)
        order.get_order_items().append(coca_cola_order_item)
        order.get_order_items().append(ice_cream_order_item)

        #step 2: execute Test Method
        total_order_amount = self.order_calculator_mock.calculate_total_order_amount(order)

        #step 3: validate Test Output
        self.assertEqual(13.2,total_order_amount)

class OrderCalculatorKSTest(unittest.TestCase):

    def setUp(self):
        self.order_calculator_ks = OrderCalculatorKS()

    def test_get_vat_rate(self):
        #step 2 : exetute Test Method
        vat_rate = self.order_calculator_ks._get_vat_rate()

        #step 3: validate Test Output
        self.assertEqual(0.18, vat_rate)

    def test_get_size_rate_amount(self):
        size_rate_amount_small = self.order_calculator_ks._get_size_rate_amount(OrderItemSize.SMALL)
        size_rate_amount_medium = self.order_calculator_ks._get_size_rate_amount(OrderItemSize.MEDIUM)
        size_rate_amount_large = self.order_calculator_ks._get_size_rate_amount(OrderItemSize.LARGE)
        size_rate_amount_xxl = self.order_calculator_ks._get_size_rate_amount(OrderItemSize.XXL)

        #validate results based on defined result
        self.assertEqual(0.7, size_rate_amount_small)
        self.assertEqual(1, size_rate_amount_medium)
        self.assertEqual(1.2, size_rate_amount_large)
        self.assertEqual(1.25, size_rate_amount_xxl)

class OrderCalculatorGerTest(unittest.TestCase):

    def setUp(self):
        self.order_calculator_ger = OrderCalculatorGER()

    def test_get_vat_rate(self):
        #step 2 : exetute Test Method
        vat_rate = self.order_calculator_ger._get_vat_rate()

        #step 3: validate Test Output
        self.assertEqual(0.19, vat_rate)

    def test_get_size_rate_amount(self):
        size_rate_amount_small = self.order_calculator_ger._get_size_rate_amount(OrderItemSize.SMALL)
        size_rate_amount_medium = self.order_calculator_ger._get_size_rate_amount(OrderItemSize.MEDIUM)
        size_rate_amount_large = self.order_calculator_ger._get_size_rate_amount(OrderItemSize.LARGE)
        size_rate_amount_xxl = self.order_calculator_ger._get_size_rate_amount(OrderItemSize.XXL)

        #validate results based on defined result
        self.assertEqual(0.8, size_rate_amount_small)
        self.assertEqual(1, size_rate_amount_medium)
        self.assertEqual(1.25, size_rate_amount_large)
        self.assertEqual(1.3, size_rate_amount_xxl)