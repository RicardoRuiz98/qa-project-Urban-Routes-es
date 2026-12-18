import data
from selenium import webdriver
from helpers import retrieve_phone_code
from page import UrbanRoutesPage


class TestUrbanRoutes:

    driver = None

    def setup_method(self):
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.chrome.service import Service
        from webdriver_manager.chrome import ChromeDriverManager
        options = Options()
        options.set_capability("goog:loggingPrefs", {'performance': 'ALL'})
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=options)

    def test_set_route(self): #prueba 1
        self.driver.get(data.urban_routes_url) #abrimos la página
        routes_page = UrbanRoutesPage(self.driver) #creamos objeto, con el usamos lo metodos
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)#se escriben ambas direcciones
        assert routes_page.get_from() == address_from #verificamos
        assert routes_page.get_to() == address_to

    # prueba 2 seleccionar tarifa Comfort
    def test_tariffa_confort(self):
        self.driver.get(data.urban_routes_url)  # abrimos la página
        routes_page = UrbanRoutesPage(self.driver)  # creamos objeto, con el usamos lo metodos
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)  # se escriben ambas direcciones
        routes_page.click_button_reservar()#da click en el botón de pedir taxi
        routes_page.click_option_comfort()#da click en la opcion comfort
        assert routes_page.get_option_comfort() == "Comfort"

    # prueba 3 rellenar el número telefónico
    def test_rellenar_numero_telefono(self):
        self.driver.get(data.urban_routes_url)  # abrimos la página
        routes_page = UrbanRoutesPage(self.driver)  # creamos objeto, con el usamos lo metodos
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)  # se escriben ambas direcciones
        routes_page.click_button_reservar()  # da click en el botón de pedir taxi
        routes_page.click_option_comfort()  # da click en la opcion comfort
        routes_page.click_phone_field()#da click en la sección del telefono para que abra la ventana
        routes_page.set_phone_number()
        routes_page.click_next_button_phone()  # Da click en el boton de siguiente
        # regresa el codigo
        code = retrieve_phone_code(self.driver)
        routes_page.set_phone_code(code)
        routes_page.click_confirm_button_phone()  # da click en el boton confirmar
        assert routes_page.get_phone_number() == data.phone_number

    #Prueba 4 Agregar metodo de pago
    def test_add_payment_method(self):
        self.driver.get(data.urban_routes_url)  # abrimos la página
        routes_page = UrbanRoutesPage(self.driver)  # creamos objeto, con el usamos lo metodos
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)  # se escriben ambas direcciones
        routes_page.click_button_reservar()  # da click en el botón de pedir taxi
        routes_page.click_option_comfort()  # da click en la opcion comfort
        routes_page.click_payment_button()#da click en los metodos de pago
        routes_page.click_payment_method_add() #da click en agregar tarjeta
        routes_page.set_card_number() #escribe el número de tarjeta
        routes_page.set_card_code() #Escribe el código
        routes_page.click_add_payment_method() #da click en agregar el metodo de pago
        assert routes_page.get_payment_method_checkmark()

    #Prueba 5 Escribir mensaje al conductor
    def test_add_message_driver(self):
        self.driver.get(data.urban_routes_url)  # abrimos la página
        routes_page = UrbanRoutesPage(self.driver)  # creamos objeto, con el usamos lo metodos
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)  # se escriben ambas direcciones
        routes_page.click_button_reservar()  # da click en el botón de pedir taxi
        routes_page.click_option_comfort()  # da click en la opcion comfort
        routes_page.set_comment_driver() #Escribe el comentario
        assert routes_page.get_driver_comment() == data.message_for_driver

    #Prueba 6 Pedir manta y panuelos
    def test_ask_blanket_tissues(self):
        self.driver.get(data.urban_routes_url)  # abrimos la página
        routes_page = UrbanRoutesPage(self.driver)  # creamos objeto, con el usamos lo metodos
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)  # se escriben ambas direcciones
        routes_page.click_button_reservar()  # da click en el botón de pedir taxi
        routes_page.click_option_comfort()  # da click en la opcion comfort
        routes_page.set_blanket_and_tissues()  #da click en el switch para tener cobija y panuelos
        assert routes_page.get_blanket_attribute() == 'true'

    #Prueba 7 Pedir 2 helados
    def test_ice_creams(self):
        self.driver.get(data.urban_routes_url)  # abrimos la página
        routes_page = UrbanRoutesPage(self.driver)  # creamos objeto, con el usamos lo metodos
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)  # se escriben ambas direcciones
        routes_page.click_button_reservar()  # da click en el botón de pedir taxi
        routes_page.click_option_comfort()  # da click en la opcion comfort
        routes_page.click_add_ice_cream() #presiona para agregar helados
        assert routes_page.get_counter_ice_cream() == '2'

    #Prueba 8 Hacer click en el boton reservar y salir modal
    def test_reserve_taxi(self):
        self.driver.get(data.urban_routes_url)  # abrimos la página
        routes_page = UrbanRoutesPage(self.driver)  # creamos objeto, con el usamos lo metodos
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)  # se escriben ambas direcciones
        routes_page.click_button_reservar()  # da click en el botón de pedir taxi
        routes_page.click_option_comfort()  # da click en la opcion comfort
        #poner el numero telefonico
        routes_page.click_phone_field()  # da click en la sección del telefono para que abra la ventana
        routes_page.set_phone_number() #escribir el numero telefonico
        routes_page.click_next_button_phone() #Da click en el boton de siguiente
        #regresa el codigo
        code = retrieve_phone_code(self.driver)
        routes_page.set_phone_code(code)
        routes_page.click_confirm_button_phone() #da click en el boton confirmar
        #agregar tarjeta
        routes_page.click_payment_button()  # da click en los metodos de pago
        routes_page.click_payment_method_add()  # da click en agregar tarjeta
        routes_page.set_card_number()  # escribe el número de tarjeta
        routes_page.set_card_code()  # Escribe el código
        routes_page.click_add_payment_method()  # da click en agregar el metodo de pago
        #cerrar ventana
        routes_page.click_x_button_payment()
        #da click en el boton reservar
        routes_page.click_order_taxi()#da click en el boton para ordenar un taxi
        assert routes_page.wait_for_order_modal() is True

    def teardown_method(self):
        self.driver.quit()
    def teardown_class(cls):
        cls.driver.quit()
