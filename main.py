"""
main.py – Es un archivo de demostración o punto de entrada. Sirve para:
- Usar el módulo
- Crear una instancia de la clase
- Probar métodos
- Mostrar cómo se ejecuta
- Ser el archivo ejecutable por el usuario
Es decir: no define funciones del módulo, solo ejecuta el módulo.
"""
from conversor import ConversorFechas

def main():
    print("=== DEMO MÓDULO CONVERSOR DE FECHAS ===")
    conversor = ConversorFechas()

    print("\nFecha actual:", conversor.fecha_actual())
    print("Fecha + 7 días:", conversor.sumar_dias(7))
    print("Fecha - 3 días:", conversor.restar_dias(3))

    print("\nConversión zona horaria:")
    print("UTC  →  America/El_Salvador:",
          conversor.convertir_zona("UTC", "America/El_Salvador"))

    print("\n--- Lectura TXT ---")
    conversor.ejemplo = "ejemplo.txt"
    print("Contenido:", conversor.leer_txt())
    print("Filtro 'hola':", conversor.filtrar_txt("hola"))

    print("\n--- Lectura CSV ---")
    conversor.datos = "datos.csv"
    print("Contenido CSV:", conversor.leer_csv())

    print("\n--- Lectura JSON ---")
    conversor.config = "config.json"
    print("Contenido JSON:", conversor.leer_json())

if __name__ == "__main__":
    main()