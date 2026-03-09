from validaciones import validarMenu, validarEntero
from gestionarherramienta import guardar_herramienta, actualizar_herramienta, eliminar_herramienta, listar_herramienta, existeherramienta
from gestionarVecino import guardar_persona, eliminar_persona, listar_persona
def herramientas():
    while True:
        op2=validarMenu('''
                            1. Agregar vecino
                            2. Actualizar lista de herramientas
                            3. Eliminar vecinos
                            4. Listar nuevas herramientas
                            5. Salir
                            ''',1,5)
        while op2==None:
                op2=validarMenu('Error, intente nuevamente!',1,5)
        match op2:
            case 1:
               guardar_herramienta()
            case 2:
                actualizar_herramienta()
            case 3:
                eliminar_herramienta()
            case 4:
                listar_herramienta()
            case 5:

                categoria   _herramienta()
            case 6:
                print('...')
            case _:
                print('No se encontró la opción.')
        if op2==5:
            break

def personas():
    while True:
        op2=validarMenu('''
                            1. Agregar
                            2. Actualizar
                            3. Eliminar
                            4. Listar
                            5. Salir
                            ''',1,5)
        while op2==None:
                op2=validarMenu('Error, intente nuevamente!',1,5)
        match op2:
            case 1:
                guardar_persona()
            case 2:
                 print('FUNCIONALIDAD POR REALIZAR')
            case 3:
                eliminar_persona()
            case 4:
              listar_persona()
            case 5:
                print('...')
            case _:
                print('No se encontró la opción.')
        if op2==5:
            break
def menu():
    while True:
        op=validarMenu('''
                        1. herramientas
                        2. Vecinos
                        3. Salir
                        ''',1,3)   
        while op==None:
            op=validarMenu('Error, intente nuevamente!',1,3)
        match op:
            case 1:
                herramientas()
            case 2:
                personas()
            case 3:
                print('Gracias por usar nuestro servicio')
            case _:
                print('NO SE ENCUENTRA LA OPCION')
        if op==3: 
            break