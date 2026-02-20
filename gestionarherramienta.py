from gestionarJson import cargar, guardar, generar_id
from validaciones import validarEntero, validarMenu, nombre_valido

ARCHIVO = "prestamo.json"

def guardar_herramienta():
    prestamo=cargar(ARCHIVO)

    nombre=input('Ingrese el nombre de la herramienta')
    while nombre_valido(nombre)==False or existeNombre(nombre)==True:
        nombre=input('Ingrese el nombre de una herramienta valida')
    
    nuevo_prestamo={
        "id": generar_id(prestamo) ,
        "nombre": nombre
    }
    prestamo.append(nuevo_prestamo)
    guardar(ARCHIVO,prestamo)
    print('PRESTAMO GUARDADO!')

def listar_herramienta():
    prestamo=cargar(ARCHIVO)

    if not prestamo:
        print ("No hay prestamos disponibles\n")
        return

    for elemento in prestamo:
        print(f'ID: {elemento["id"]} -> {elemento["nombre"]}')
    print()

def existeNombre(nombre):
    prestamo=cargar(ARCHIVO)
    for elemento in prestamo:
        if nombre.lower()==elemento["nombre"].lower():
            return True
    return False
    

def actualizar_herramienta():
    prestamo=cargar(ARCHIVO)
    listar_herramienta()
    id_herramientas=validarEntero("Escoja el id a actualizar")
    while(id_herramientas==None):
        id_herramientas=validarEntero("Error, Escoja el id a actualizar")
        
    for elemento in prestamo:
        if id_herramientas==elemento["id"]:
            nombre=input('Ingrese el nombre de la herramienta')
            while nombre_valido(nombre)==False:
                nombre=input('Ingrese el nombre de la herramienta')
            elemento["nombre"]=nombre
            guardar(ARCHIVO, prestamo)
            print('Prestamo tomado!')
            return
    print("La herramienta no existe. \n")

def eliminar_herramienta():
    contador_aux=0
    vecinos=cargar(ARCHIVO)
    listar_herramienta()
    id_vecinos=validarEntero("Escoja el id a eliminar")
    while(id_vecinos==None):
        id_vecinos=validarEntero("Error, Escoja el id a eliminar")
        
    for elemento in vecinos:
        if id_vecinos==elemento["id"]:
            vecinos.pop(contador_aux)
            guardar(ARCHIVO, vecinos)
            print('herramienta eliminada!')
            return
        contador_aux+=1
    print("La herramienta no existe. \n")



def existeherramienta(id_buscado):
    herramientas = cargar(ARCHIVO)
    for h in herramientas:
        if h["id"] == id_buscado:
            return h
    return None
    
    