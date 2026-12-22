import pandas as pd


"""
Aquí hacemos el tratamiento de archivos. El CSVFileManager
tiene un path que usa para dos objetivos: uno, leer el CSV
que se encuentra en este path y devolver los datos como
dataframe. Y dos, crear en este path un archivo CSV que
contenga los datos presentes en un dataframe.
"""


class CSVFileManager:
  def __init__(self,path: str):
    self.path = path
  def read(self) -> str:
    return pd.read_csv(self.path)  
  def write(self, dataFrame):
    dataFrame.to_csv(self.path, index = False)