from abc import ABC, abstractmethod
from .file_manager import *
from users.user import *
from products.product import *

class Converter(ABC):
  @abstractmethod
  def convert(self,dataFrame,*args) -> list:
      pass  
  def print(self, objects):
    for item in objects:
      print(item.describe())
  def extract(self, path: str):
    manager = CSVFileManager(path)
    dataframe = manager.read()
    return self.convert(dataframe)


"""
La manera en que vamos a implementar el conversor, por ejemplo para cajeros:
Primero, creamos una lista vacía. Iteramos sobre el dataframe dado y para 
cada hilera creamos un objeto de clase Cashier. Con los datos que extraemos
de las columnas, construimos los objetos.

Para Product, hacemos exactamente igual, salvo que el número de atributos
es diferente y por lo tanto cambian las columnas que debemos leer de cada
dataframe. Además, queremos crear un objeto adecuado a cada producto: leemos
el código de barras para saber si es una hamburguesa, una bebida, etc. En el
caso actual, las listas de productos ya contienen solamente un tipo de
producto, pero con este método más general el conversor puede trabajar
también con listas mezcladas.

Para tener las capacidad de leer CSV y sacar igualmente la lista de objetos
con un método "extract", creamos un CSVFileManager que lea este CSV y
devuelva un dataframe, esto ya lo tenemos hecho en el módulo file_manager.
Con el dataframe hecho usamos el método convert de manera normal. Esto lo he
acabado poniendo como método de la clase abstracta Converter porque hacía
exactamente lo mismo para las tres clases de abajo.
"""


class CashierConverter(Converter):
  def convert(self, dataFrame):
    cashiers = []
    for row in dataFrame.itertuples(index=False, name=None):
        current_cashier = Cashier(row[1], row[0], row[2], row[3], row[4])
        cashiers.append(current_cashier)
    return cashiers

class CustomerConverter(Converter):
  def convert(self, dataFrame):
    customers = []
    for row in dataFrame.itertuples(index=False, name=None):
        current_customer = Customer(row[1], row[0], row[2], row[3], row[4])
        customers.append(current_customer)
    return customers

class ProductConverter(Converter):
  def convert(self, dataFrame):
    products = []
    for row in dataFrame.itertuples(index=False, name=None):
        if row[0].startswith("HM"):
          current_product = HappyMeal(row[0], row[1], row[2])
        elif row[0].startswith("H"):
          current_product = Hamburger(row[0], row[1], row[2])
        elif row[0].startswith("G"):
          current_product = Soda(row[0], row[1], row[2])
        elif row[0].startswith("B"):
          current_product = Drink(row[0], row[1], row[2])
        else:
          continue

        products.append(current_product)
    return products