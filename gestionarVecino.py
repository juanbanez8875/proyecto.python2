from gestionarJson import cargar, guardar, generar_id
from validaciones import validarEntero, validarMenu, nombre_valido
from gestionarherramienta import guardar_herramienta, actualizar_herramienta, eliminar_herramienta, listar_herramienta, existeherramienta
ARCHIVO = "vecino.json"

def guardar_persona():
    print('herramienta tomada!')

def listar_persona():
    vecinos=cargar(ARCHIVO)

    if not vecinos:
        print ("No hay vecinos\n")
        return

    for elemento in vecinos:
        print(f'ID: {elemento["id"]} -> {elemento["nombre"]} -> {elemento["vecinos_id"]}')
    print()

def existevecinos(id_vecinos):
    lista_vecinos=cargar("vecinos.json")
    for elemento in lista_vecinos:
        if id_vecinos==elemento["id"]:
            return True
    return None

def eliminar_persona():
    contador_aux=0
    vecinos=cargar(ARCHIVO)
    listar_herramienta()
    id_persona=validarEntero("Escoja el id a eliminar")
    while(id_vecinos==None):
        id_vecinos=validarEntero("Error, Escoja el id a eliminar")
        
    for elemento in vecinos:
        if id_vecinos==elemento["id"]:
            vecinos.pop(contador_aux)
            guardar(ARCHIVO, vecinos)
            print('vecino eliminado!')
            return
        contador_aux+=1
    print("El vecino no existe. \n")
    
    