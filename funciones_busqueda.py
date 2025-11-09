
#ejercicio 1: Implementación Básica de Búsqueda Lineal

def busqueda_lineal_simple(lista, elemento):

    for i in range (len(lista)):
        if lista[i] == elemento:
            return i
    return -1        
    

#ejercicio 2: Búsqueda en Lista de Productos

def buscar_producto_por_nombre(productos, nombre):

    for producto in productos:
        if producto["nombre"].lower() == nombre.lower():
            return producto
    return None 

def buscar_producto_por_id (productos, id):

    for producto in productos:
        if producto["id"] == id:
            return producto
    return None

def buscar_productos_por_categoria(productos, categoria):

    resultado = []
    for producto in productos:
        if producto["categoria"].lower() == categoria.lower():
            resultado.append(producto)
    return resultado


#ejercicio 3: Búsqueda de Empleados

def buscar_empleado_por_nombre(empleados, nombre, apellido):

    for empleado in empleados:
        if (empleado["nombre"].lower() == nombre.lower() and empleado["apellido"].lower() == apellido.lower()):
            return empleado
    return None

def buscar_empleado_por_departamento(empleados, departamento):

    encontrados = []
    for empleado in empleados:
        if empleado["departamento"].lower() == departamento.lower():
            encontrados.append(empleado)
    return encontrados

def buscar_empleados_activos(empleados):

    activos = []
    for empleado in empleados:
        if empleado["activo"]:
            activos.append(empleado)
    return activos
            

#ejercicio 4: Búsqueda por Disponibilidad

def buscar_productos_disponibles(productos):

    resultados = []
    for producto in productos:
        if producto["stock"] > 0:
            resultados.append(producto)
    return resultados

def buscar_rango_precios(productos, precio_min, precio_max):

    resultado = []
    for producto in productos:
        if precio_min <= producto["precio"] <= precio_max:
            resultado.append(producto)
    return resultado

def buscar_marca_especifica(productos, marca):
    
    resultados = []
    for producto in productos:
        if producto["marca"].lower() == marca.lower():
            resultados.append(producto)
    return resultados

def contar_productos_categoria(productos, categoria):

    conteo = 0
    for producto in productos:
        if producto["categoria"].lower() == categoria.lower():
            conteo += 1
    return conteo
    
