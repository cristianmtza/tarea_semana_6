"""
conversor.py – Este archivo contiene la lógica principal del módulo, organizada en una clase que realiza todas las operaciones relacionadas con:
- fechas
- horarios
- zonas horarias
- lectura de archivos (.txt, .csv, .json)
- procesamiento de datos cargados

Es decir, es el corazón del sistema.
"""
from datetime import date, datetime, timedelta
import csv
import json
import zoneinfo

class ConversorFechas:
    def __init__(self, ejemplo = None, datos = None, config= None):
        self.ejemplo = ejemplo
        self.datos = datos
        self.config = config

    def fecha_actual(self):
        return date.today()

    def sumar_dias(self, cantidad):
        return date.today() + timedelta(days=cantidad)

    def restar_dias(self, cantidad):
        return date.today() - timedelta(days=cantidad)

    def convertir_zona(self, zona_origen, zona_destino):
        dt = datetime.now(zoneinfo.ZoneInfo(zona_origen))
        return dt.astimezone(zoneinfo.ZoneInfo(zona_destino))

    def leer_txt(self):
        with open(self.ejemplo, "r") as f:
            self.datos = [line.strip() for line in f.readlines()]
        return self.datos

    def leer_csv(self):
        contenido = []
        with open(self.datos, "r") as f:
            lector = csv.reader(f)
            for fila in lector:
                contenido.append(fila)
        self.datos = contenido
        return self.datos

    def leer_json(self):
        with open(self.config, "r") as f:
            self.datos = json.load(f)
        return self.datos

    def contar_elementos(self):
        if self.datos is None:
            return 0
        return len(self.datos)

    def filtrar_txt(self, palabra):
        if not isinstance(self.datos, list):
            return []
        return [l for l in self.datos if palabra.lower() in l.lower()]