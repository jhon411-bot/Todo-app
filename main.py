from tareas import añadir_tarea, ver_tareas, completar_tarea, eliminar_tarea

tareas =[]

while True:
    print("\n--- TODO APP ---")
    print("1. Añadir tarea")
    print("2. Ver tareas")
    print("3. Marcar como completada")
    print("4. Eliminar tarea")
    print("5. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        añadir_tarea(tareas)
    
    elif opcion == "2":
        ver_tareas(tareas)

    elif opcion == "3":
        completar_tarea(tareas)
    
    elif opcion == "4":
        eliminar_tarea(tareas)
    
    elif opcion == "5":
        print("Adiós")
        break
    else:
        print("Opción no válida")
        