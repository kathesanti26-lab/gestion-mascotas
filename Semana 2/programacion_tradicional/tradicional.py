# Programación Tradicional - Gestión de mascotas

def registrar_mascota():
    print("=== REGISTRO DE MASCOTA ===")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = input("Ingrese la edad de la mascota: ")
    return nombre, especie, edad

def mostrar_informacion(nombre, especie, edad):
    print("\n--- INFORMACIÓN DE LA MASCOTA ---")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} años")

# Programa principal
nombre, especie, edad = registrar_mascota()
mostrar_informacion(nombre, especie, edad)