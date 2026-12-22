from abc import ABC, abstractmethod


"""
Definimos la clase abstracta User y luego los dos tipos de usuario:
el cajero, que además tiene un horario y salario, y el cliente, que
tiene email y código postal. Ambos usan diferentes atributos en sus
descripciones.
"""


class User(ABC):
  def __init__(self, dni:str, name:str, age:int):
    self.dni = dni
    self.name = name
    self.age = age    
   
  @abstractmethod
  def describe(self):
      pass

class Cashier(User): 
  def __init__(self, dni:str, name:str, age:int, timeTable:str, salary:float):
    super().__init__(dni, name, age)
    self.timeTable = timeTable
    self.salary = salary      
 
  def describe(self):
        return f"Cashier - Name: {self.name}, DNI: {self.dni} , Timetable: {self.timeTable}, Salary: {self.salary}."

class Customer(User):
  def __init__(self, dni:str, name:str, age:int, email:str, postalCode:str):
    super().__init__(dni, name, age)
    self.email = email
    self.postalCode = postalCode

  def describe(self):
        return f"Customer - Name: {self.name}, DNI: {self.dni} , Age: {self.age}, Email: {self.email}, Postal Code: {self.postalCode}"