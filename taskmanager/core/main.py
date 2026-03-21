from .users import register_user, list_users, get_user
from .tasks import create_task, list_tasks, get_task, assign_task, update_state_task, delete_task
from .exceptions import ValidationError

def show_menu():
    while True:
        print("\nGestor de Tareas Colaborativo")
        print("1. Registrar usuario")
        print("2. Listar usuarios")
        print("3. Mostrar usuario por id")
        print("4. Crear tarea")
        print("5. Listar tareas")
        print("6. Mostrar tarea por id")
        print("7. Asignar tarea")
        print("8. Actualizar estado de tarea")
        print("9. Eliminar tarea")
        print("0. Salir")

        option = input("Selecciona una opción: ")

        if option == "1":
            try:
                name = input("Nombre: ")
                email = input("Correo: ")
                role = input("Rol (administrador/colaborador): ")
                user = register_user(name, email, role)
                print("Usuario registrado:", user)
            except ValidationError as error:
                print(error)

        elif option == "2":
            print("\nUsuarios registrados:")
            for user in list_users():
                print(user)

        elif option == "3":
            print("\nDetalle usuario:")
            id = input("Ingresa ID de usuario: ")
            print(get_user(int(id)))

        elif option == "4":
            try:
                title = input("Título: ")
                description = input("Descripción: ")
                task = create_task(title, description)
                print("Tarea creada:", task)
            except ValidationError as error:
                print(error)

        elif option == "5":
            print("\nTareas en sistema:")
            for task in list_tasks():
                print(task)

        elif option == "6":
            print("\nDetalle de tarea:")
            id = input("Ingresa ID de tarea: ")
            print(get_task(int(id)))

        elif option == "7":
            task_id = int(input("ID de la tarea a asignar: "))
            user_id = int(input("ID del usuario: "))
            task = assign_task(task_id, user_id)
            if task:
                print("Tarea asignada: ", task)
            else:
                print("No se encontró la tarea.")

        elif option == "8":
            try:
                task_id = int(input("ID de la tarea a actualizar: "))
                state = input("Nuevo estado (pendiente/en progreso/completada): ")
                task = update_state_task(task_id, state)
                if task:
                    print("Estado actualizado: ", task)
                else:
                    print("No se encontró la tarea.")
            except ValidationError as error:
                print(error)

        elif option == "9":
            task_id = int(input("ID de la tarea a eliminar: "))
            task = delete_task(task_id)
        
        elif option == "0":
            print("Saliendo del sistema.")
            break

        else:
            print("Opción no válida.")

if __name__ == "__main__":
    show_menu()
