#sistema principal

from datos_ejemplo import productos, empleados 
from funciones_busqueda import *

#menú principal 
def menu_principal():

    while True: 

        print("\n Sistema de Tienda de Electrónica TechStore")
        print("1. búsqueda en productos")
        print("2. búsqueda en empleados")
        print("3. búsquedas condicionales")
        print("4.salir")

        opcion = input("Seleccione una opción: ")

        if opcion =="1":
            submenu_productos()
        elif opcion =="2":
            submenu_empleados()
        elif opcion =="3":
            submenu_condicionales()
        elif opcion == "4":
            print("Saliendo del sistema")
        else:
            print("opción no válida, intente nuevamente.")


#submenú productos
def submenu_productos():

    while True:
        print("\n Menú de productos ")
        print("1. Buscar producto por nombre")
        print("2. Buscar producto por ID")
        print("3. Buscar productos por categoría")
        print("4. volver al menú principal")

        opcion =input("seleccione una opción: ")

        if opcion == "1":
            nombre = input("ingrese el nombre del producto: ")
            resultado = buscar_producto_por_nombre(productos, nombre)
            if resultado:
                print("produto encontrado.", resultado)
            else:
                print("producto no encontrado.")

        elif opcion == "2":
            id_producto = int(input("Ingrese el ID del producto: "))
            resultado = buscar_producto_por_id(productos, id_producto)
            if resultado:
                print("Producto encontrado:", resultado)
            else:
                print("No se encontraron resultados con ese ID.")
            
        elif opcion == "3":
            categoria = input("Ingrese la categoría: ")
            resultado = buscar_productos_por_categoria(productos, categoria)
            if resultado:
                print(f" Se encontraron {len(resultado)} productos en la categoría '{categoria}':")
                for r in resultado:
                    print(r["nombre"])
            else:
                print("No se encontraron productos en esa categoría.")

        elif opcion == "4":
            break
        else:
            print("opcion no válida")

#submenú empleados 
def submenu_empleados():

    while True:
        print("\n Menú de empleados ")
        print("1. Buscar empleado por nombre y apellido")
        print("2. Buscar empleados por departamento")
        print("3. Mostrar empleados activos")
        print("4. volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre del empleado: ")
            apellido = input("Apellido del empleado: ")
            resultado = buscar_empleado_por_nombre(empleados, nombre, apellido)
            if resultado:
                print("Empleado encontrado:", resultado)
            else:
                print("No se encontró un empleado con ese nombre.")

        elif opcion == "2":
            departamento = input("Ingrese el departamento: ")
            resultados = buscar_empleado_por_departamento(empleados, departamento)
            if resultados:
                print(f" Empleados en el departamento '{departamento}':")
                for r in resultados:
                    print(r["nombre"], r["apellido"])
            else:
                print("No se encontraron empleados en ese departamento.")

        elif opcion == "3":
            activos = buscar_empleados_activos(empleados)
            if activos:
                print("Empleados activos:")
                for a in activos:
                    print(a["nombre"], a["apellido"])
            else:
                print("No hay empleados activos.")
       
        elif opcion == "4":
            break
        else:
            print("opción no válida")
        

#submenú de búsquedas condicionales 
def submenu_condicionales():
    while True:
        print("\n Menú de búsquedas condicionales ")
        print("1. Buscar productos disponibles")
        print("2. Buscar productos por rango de precios")
        print("3. Buscar productos por marca específica")
        print("4. Contar productos por categoría")
        print("5. Volver al menú principal")

        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            disponibles = buscar_productos_disponibles(productos)
            if disponibles:
                print("Productos disponibles en stock:")
                for d in disponibles:
                    print(d["nombre"], "| Stock:", d["stock"])
            else:
                print("No hay productos disponibles en el momento.")

        elif opcion == "2":
            try:
                minimo = float(input("Ingrese el precio mínimo: "))
                maximo = float(input("Ingrese el precio máximo: "))
                resultados = buscar_rango_precios(productos, minimo, maximo)
                if resultados:
                    print(f" Productos entre ${minimo} y ${maximo}:")
                    for r in resultados:
                        print(r["nombre"], "| Precio:", r["precio"])
                else:
                    print("No se encontraron productos en ese rango de precios.")
            except ValueError:
                print("ingrese valores numéricos válidos.")

        elif opcion == "3":
            marca = input("Ingrese la marca: ")
            resultados = buscar_marca_especifica(productos, marca)
            if resultados:
                print(f"Productos de la marca '{marca}':")
                for r in resultados:
                    print(r["nombre"])
            else:
                print("No hay productos de esa marca.")
    
        elif opcion == "4":
            categoria = input("Ingrese la categoría: ")
            cantidad = contar_productos_categoria(productos, categoria)
            print(f" Hay {cantidad} productos en la categoría '{categoria}'.")

        elif opcion == "5":
            break
        else:
            print("opción no válida.")

if __name__ == "__main__":
    print(" Bienvenido al sistema de tienda techstore ")
    menu_principal()

