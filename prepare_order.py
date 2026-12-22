#Importamos absolutamente todo:
from orders.order import *
from products import *
from users import *
from util import *
import datetime as dt
import pandas as pd

# Para leer los archivos, componemos los paths primero:
data_folder = "C:/Users/JAntoja/Python_exercises/python-b1-proyecto-final"
cashiers_path = data_folder + "/data/cashiers.csv"
customers_path = data_folder + "/data/customers.csv"
drinks_path = data_folder + "/data/drinks.csv"
hamburgers_path = data_folder + "/data/hamburgers.csv"
happyMeals_path = data_folder + "/data/happyMeal.csv"
sodas_path = data_folder + "/data/sodas.csv"

# Y aquí el path para los posibles CSV que generemos:
gen_path = data_folder + "/csv_generados/orden_exportada.csv"


"""
Los converters que hemos hecho pueden generar las listas de objetos
directamente desde el path. Para los cuatro productos, podemos usar
un solo converter.
"""


cashier_con = CashierConverter()
cashiers_list = cashier_con.extract(cashiers_path)
#cashier_con.print(cashiers_list)

customer_con = CustomerConverter()
customers_list = customer_con.extract(customers_path)
#customer_con.print(customers_list)

product_con = ProductConverter()
drinks_list = product_con.extract(drinks_path)
#product_con.print(drinks_list)
hamburgers_list = product_con.extract(hamburgers_path)
#product_con.print(hamburgers_list)
happyMeals_list = product_con.extract(happyMeals_path)
#product_con.print(happyMeals_list)
sodas_list = product_con.extract(sodas_path)
#product_con.print(sodas_list)


"""
Con todo esto ya podemos empezar a construir pedidos. He decidido hacer
que la búsqueda de cajero/a y cliente sean métodos de "PrepareOrder",
puesto que haciéndolo así, más adelante sería menos complicado adaptar
el código para hacer varios pedidos seguidos sin estar limitados a las
mismas personas todo el rato.

"""


class PrepareOrder:
        def __init__(self):
                pass

        # Para encontrar el cajero, preguntamos por su DNI y luego
        # iteramos sobre la lista hasta encontrarlo y devolverlo:
        def find_cashier(self):
                cashier_con.print(cashiers_list)
                input_dni = str(input("\n" + "¿Qué cajero/a está atendiendo?"
                " Por favor, escriba el DNI:"))
                for c in cashiers_list:
                        curr_dni = str(c.dni)
                        if curr_dni == input_dni:
                                found_cashier = c
                                print(f"Cajero/a: {found_cashier.name} \n")
                        else:
                                continue
                return found_cashier

        # Para encontrar el cliente, hacemos lo mismo:
        def find_customer(self):
                customer_con.print(customers_list)
                input_dni = str(input("\n" + "¿Qué cliente está comprando?"
                "Por favor, escriba el DNI:"))
                for c in customers_list:
                        curr_dni = str(c.dni)
                        if curr_dni == input_dni:
                                found_customer = c
                                print(f"Cliente: {found_customer.name} \n")
                        else:
                                continue
                return found_customer

        # Ahora para mostrar los productos disponibles:
        def offer_products(self):
                print("Aquí la oferta de productos, separados en categorías"\
                " en ningún orden particular."
                " Primero, bebidas:\n")
                product_con.print(drinks_list)
                print("\n" + "Segundo, hamburguesas:\n")
                product_con.print(hamburgers_list)
                print("\n" + "Tercero, Happy Meals:\n")
                product_con.print(happyMeals_list)
                print("\n" + "Y finalmente, gaseosas:\n")
                product_con.print(sodas_list)
                pass


        """
        Pediremos al usuario que elija un producto cada vez. Los iremos
        añadiendo a una lista y preguntando en qué momento quiere finalizar
        el pedido. Mientras no pase esto, seguiremos preguntando en un
        bucle por más productos, y ofreciendo la oportunidad de ver la
        cesta o finalizar cada vez. Usamos la clase Order y sus métodos
        para añadir artículos, calcular el total y enseñar la cesta.
        """


        def shopping_basket(self, cashier, customer):
                currentOrder = Order(cashier, customer)
                comprando = True
                while comprando == True:
                        what_do = input("\n ¿Qué producto desea añadir?\
                        Introduzca el Id adecuado. Para ver la cesta,\
                        escriba Cesta y para finalizar el pedido, escriba\
                        Finalizar. \n")
                        if what_do == "Cesta" or what_do == "cesta":
                                currentOrder.show()
                        elif what_do == "Finalizar" or what_do == "finalizar":
                                print("\n Orden completada, ¡gracias!")
                                comprando = False
                        else:
                                found_bool = False
                                for p in (drinks_list + hamburgers_list + 
                                        happyMeals_list + sodas_list):
                                        if what_do == str(p.id):
                                                found_product = p.name
                                                currentOrder.add(p)
                                                found_bool = True
                                        else:
                                                continue
                                if found_bool == True:
                                        print(f"Producto añadido: {found_product}")
                                else:
                                        print("Input inválido. Por favor introduzca" \
                                        "un Id correcto, Cesta o Finalizar.")
                return currentOrder.calculateTotal()


        """
        Hacemos un último método que nos permita exportar a CSV algunos
        datos de cada orden. Tomamos el cajero, cliente y total que hemos
        calculado anteriormente y añadimos la fecha y hora que obtenemos
        aquí mismo. Por si acaso, preguntamos antes de generarlo, y hasta
        tener una respuesta que sea Y o N no hacemos nada.
        """


        def export_order(self, cashier, customer, total):
                decision = False
                while decision == False:
                        receipt_bool = input("¿Desea exportar un CSV de la orden? (Y/N) ")
                        if receipt_bool == "N" or receipt_bool == "n":
                                print("Entendido, vuelva pronto!")
                                decision = True
                        elif receipt_bool == "Y" or receipt_bool == "y":
                                orderExporter = CSVFileManager(gen_path)
                                order_data = pd.DataFrame([cashier.dni, customer.dni, dt.datetime.now(), total], ["DNI cajero","DNI comprador" ,"Fecha y hora de la venta" ,"Total (EUR)" ])
                                print(order_data)
                                orderExporter.write(order_data)
                                print("Orden exportada.")
                                decision = True
                        else:
                                print("Mal input, vuelva a intentarlo.")


        def do_everything(self):
                current_cashier = self.find_cashier()
                current_customer = self.find_customer()
                self.offer_products()
                current_total = self.shopping_basket(current_cashier, current_customer)
                self.export_order(current_cashier, current_customer, current_total)
                pass


pass

testOrder = PrepareOrder()
testOrder.do_everything()

# testOrder.find_cashier()
# testOrder.find_customer()
# testOrder.offer_products()
# testOrder.shopping_basket()

