import sqlite3

# Conectar
conexion = sqlite3.connect("usuarios.db")
cursor = conexion.cursor()

print("\n--- CONTENIDO DE LA BASE DE DATOS EDER ---")
try:
    cursor.execute("SELECT * FROM usuarios")
    filas = cursor.fetchall()
    
    if not filas:
        print("La tabla está vacía o no hay datos aún.")
    else:
        for fila in filas:
            print(f"ID: {fila[0]} | Nombre: {fila[1]} | Edad: {fila[2]} | Cat: {fila[3]}")
except Exception as e:
    print(f"Error: {e} (¿Seguro que ya corriste la App y guardaste algo?) ")

conexion.close()