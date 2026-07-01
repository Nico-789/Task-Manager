import json
import sys
from datetime import datetime
tasks=[]


def add_task(descripcion):    
    try:
        with open("tareas.json", "r") as f:
            tasks = json.load(f)
    except FileNotFoundError:
        tasks = []
        
    new_id=len(tasks) + 1

    task={
        "id":new_id,
        "descripcion":descripcion,
        "status":"to do",
        "created_at": str(datetime.now()),
        "updated_at": str(datetime.now())
    }
    tasks.append(task)
    with open("tareas.json", "w") as f:
        json.dump(tasks, f, indent=4)
          
    
    

def list_tasks(filtro=None):
    try:
        with open("tareas.json", "r") as f:
            tasks = json.load(f)
    except FileNotFoundError:
        print("No hay tareas registradas aún.")
        return 
    
    for task in tasks:
        if filtro is None or task["status"] == filtro:
          print(f"ID: {task['id']}")
          print(f"Descripcion: {task['descripcion']}")
          print(f"Estado: {task['status']}")
          print(f"creado a: {task['created_at']}")
          print(f"actualizado a: {task['updated_at']}")
          print("-" * 20)



def delete_task(id_tarea):
    try:
        with open("tareas.json", "r") as f:
            tasks = json.load(f)
    except FileNotFoundError:
        print("error")
        return

    
    id_convertido = int(id_tarea)
    for task in tasks:
        if task["id"] == id_convertido:
            tasks.remove(task)
            break
            
    with open("tareas.json", "w") as f:
        json.dump(tasks, f, indent=4)


def actualizar_status(status, id):
    try:
        with open("tareas.json", "r") as f:
            tasks = json.load(f)
    except FileNotFoundError:
        print("Error")
        return

    encontrada = False

    for task in tasks:
        if task["id"] == id:
            encontrada = True
            task["status"] = status
            task["updated_at"] = str(datetime.now())
            print("Estado actualizado correctamente")
            break

    if not encontrada:
        print("No se encontró ninguna tarea")

    with open("tareas.json", "w") as f:
        json.dump(tasks, f, indent=4)



# Verificamos que el usuario haya escrito al menos un comando
if len(sys.argv) > 1:
    comando = sys.argv[1]

    if comando == "add":
        # Verificamos que haya escrito la descripción
        if len(sys.argv) > 2:
            add_task(sys.argv[2])
        else:
            print("Error: Debes proporcionar una descripción para la tarea.")

    elif comando == "list":
        # Si escribió un tercer argumento (como 'to do' o 'done'), lo pasamos como filtro
        filtro = sys.argv[2] if len(sys.argv) > 2 else None
        list_tasks(filtro)

    elif comando == "delete":
        # Verificamos que haya puesto el ID a eliminar
        if len(sys.argv) > 2:
            delete_task(sys.argv[2])
        else:
            print("Error: Debes proporcionar el ID de la tarea a eliminar.")
            
    else:
        print("Comando no reconocido. Usa 'add', 'list' o 'delete'.")
else:
    print("Uso: python tracker.py [add|list|delete] [argumentos]")
