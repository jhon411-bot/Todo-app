def añadir_tarea(lista):
    texto = input("Escribe la tarea: ").strip()

    if not texto:
        print("Tarea vacía")
        return
    print("\nEstado de la tarea:")
    print("1. Pendiente")
    print("2. En progreso")
    print("3. Hecha")

    opcion = input("Elige estado: ")

    if opcion == "1":
        estado = "pendiente"
    elif opcion == "2":
        estado = "en progreso"
    elif opcion == "3":
        estado = "hecha"
    else:
        estado = "pendiente"

    tarea = {
        "texto": texto,
        "estado": estado
    }

    lista.append(tarea)
    print("Tarea añadida")

def ver_tareas(lista):
    if not lista:
        print("No hay tareas")
        return
    
    for i, t in enumerate(lista, 1):
        print(f"{i}. {t['texto']}- estado: {t['estado']}")

def completar_tarea(lista):
    if not lista:
        print("No hay tareas")
        return
    
    ver_tareas(lista)

    try:
        indice = int(input("Número de tarea: ")) - 1

        if 0 <= indice < len(lista):
            lista[indice]["completada"] = True
            print("Tarea completa")
        else:
            print("Número inválido")
    except:
        print("Entrada inválida")

def eliminar_tarea(lista):
    if not lista:
        print("No hay tareas")
        return
    
    ver_tareas(lista)

    try:
        indice = int(input("Número a eliminar: ")) - 1

        if 0 <= indice < len(lista): 
            lista.pop(indice)
            print("Tarea eliminada")
        else:
            print("Número inválido")
    except:
        print("Entrada inválida")
        
