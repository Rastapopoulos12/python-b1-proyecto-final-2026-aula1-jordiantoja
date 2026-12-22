from abc import ABC, abstractmethod


"""
Aquí definimos la clase abstracta FoodPackage, con el método "describe(self)"
que genera una descripcioón en base a los atributos pack y material. Luego,
para las cuatro clases herederas, el método "pack(self)" y "material(self")
devuelven la información necesaria para la descripción.
"""


class FoodPackage (ABC): 
    @abstractmethod
    def pack(self)  -> str:
        pass
    @abstractmethod
    def material(self) -> str:
        pass
    def describe(self):
        return f"Empaque: {self.pack()} , Material: {self.material()}"    
    
class Wrapping(FoodPackage):  
    def __init__(self):
       super().__init__()
    def pack(self):
       return "Food Wrap Paper"
    def material(self):
       return "Aluminium"

class Bottle(FoodPackage):  
    def __init__(self):
       super().__init__()
    def pack(self):
       return "Bottle"
    def material(self):
       return "Plastic"
      
class Glass(FoodPackage):  
    def __init__(self):
       super().__init__()
    def pack(self):
       return "Glass"
    def material(self):
       return "Cardboard"

class Box(FoodPackage):  
    def __init__(self):
       super().__init__()
    def pack(self):
       return "Box"
    def material(self):
       return "Cardboard"