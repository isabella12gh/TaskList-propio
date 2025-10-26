import datetime

class Task:
    def __init__(self, title, category=None, deadline=None):
        self.title = title
        self.completed = False
        self.category = category
        self.deadline = deadline  # datetime.date
        self.created_at = datetime.date.today()

    def __str__(self):
        status = "✅" if self.completed else "❌"
        deadline_str = self.deadline.strftime("%d/%m/%Y") if self.deadline else "Sin fecha"
        return f"{status} {self.title} | Categoría: {self.category or 'Ninguna'} | Límite: {deadline_str}"


class TaskList:
    def __init__(self):
        self.tasks = []
        self.minimal_mode = False

    def add_task(self):
        title = input("Título de la tarea: ")
        category = input("Categoría (opcional): ") or None
        date_input = input("Fecha límite (dd/mm/yyyy, opcional): ")
        deadline = None
        if date_input:
            try:
                day, month, year = map(int, date_input.split("/"))
                deadline = datetime.date(year, month, day)
            except ValueError:
                print("⚠️ Fecha no válida, se omitirá el límite.")
        self.tasks.append(Task(title, category, deadline))
        print("✅ Tarea agregada con éxito.")

    def delete_task(self):
        self.show_tasks()
        try:
            index = int(input("Número de tarea a eliminar: ")) - 1
            self.tasks.pop(index)
            print("🗑️ Tarea eliminada.")
        except (ValueError, IndexError):
            print("⚠️ Opción inválida.")

    def complete_task(self):
        self.show_tasks()
        try:
            index = int(input("Número de tarea completada: ")) - 1
            self.tasks[index].completed = True
            print("Tarea marcada como completada.")
        except (ValueError, IndexError):
            print("⚠️ Opción inválida.")

    def edit_task(self):
        self.show_tasks()
        try:
            index = int(input("Número de tarea a editar: ")) - 1
            new_title = input("Nuevo título (dejar vacío para mantener): ")
            new_category = input("Nueva categoría (dejar vacío para mantener): ")
            new_deadline = input("Nueva fecha límite (dd/mm/yyyy, dejar vacío para mantener): ")

            task = self.tasks[index]
            if new_title:
                task.title = new_title
            if new_category:
                task.category = new_category
            if new_deadline:
                try:
                    d, m, y = map(int, new_deadline.split("/"))
                    task.deadline = datetime.date(y, m, d)
                except ValueError:
                    print("Fecha no válida, no se cambió.")
            print("Tarea actualizada.")
        except (ValueError, IndexError):
            print("⚠️ Opción inválida.")

    def show_tasks(self, filter_func=None):
        print("\n📋 Lista de tareas:")
        filtered = list(filter(filter_func, self.tasks)) if filter_func else self.tasks
        if not filtered:
            print("No hay tareas para mostrar.")
            return
        for i, task in enumerate(filtered, 1):
            if self.minimal_mode:
                status = "✅" if task.completed else "❌"
                print(f"{i}. {status} {task.title}")
            else:
                print(f"{i}. {task}")
        print()

    def show_upcoming(self):
        today = datetime.date.today()
        upcoming = [t for t in self.tasks if t.deadline and not t.completed and (t.deadline - today).days <= 3]
        if not upcoming:
            print("📅 No hay tareas próximas a vencer.")
        else:
            print("\n🔔 Tareas próximas a vencer (en los próximos 3 días):")
            self.show_tasks(lambda t: t in upcoming)

    def sort_tasks(self):
        print("Ordenar por: 1) Fecha  2) Categoría  3) Estado")
        choice = input("Opción: ")
        if choice == "1":
            self.tasks.sort(key=lambda t: (t.deadline or datetime.date.max))
        elif choice == "2":
            self.tasks.sort(key=lambda t: t.category or "")
        elif choice == "3":
            self.tasks.sort(key=lambda t: t.completed)
        print("Tareas ordenadas.")

    def toggle_minimal_mode(self):
        self.minimal_mode = not self.minimal_mode
        mode = "Simple" if self.minimal_mode else "Detallado"
        print(f"Modo cambiado a: {mode}")

    def clear_completed(self):
        before = len(self.tasks)
        self.tasks = [t for t in self.tasks if not t.completed]
        after = len(self.tasks)
        print(f"🧹 Se eliminaron {before - after} tareas completadas.")


def menu():
    tasklist = TaskList()

    options = {
        "1": tasklist.add_task,
        "2": tasklist.delete_task,
        "3": tasklist.complete_task,
        "4": tasklist.show_tasks,
        "5": tasklist.edit_task,
        "6": tasklist.show_upcoming,
        "7": tasklist.sort_tasks,
        "8": tasklist.toggle_minimal_mode,
        "9": tasklist.clear_completed
    }

    while True:
        print("""
========= 📝 TaskList Avanzada =========
1. Agregar tarea
2. Eliminar tarea
3. Marcar como completada
4. Mostrar tareas
5. Editar tarea
6. Ver próximas a vencer
7. Ordenar tareas
8. Cambiar modo (simple/detallado)
9. Eliminar completadas
0. Salir
=======================================
""")
        choice = input("Selecciona una opción: ")
        if choice == "0":
            print("👋 Saliendo del programa...")
            break
        action = options.get(choice)
        if action:
            action()
        else:
            print("⚠️ Opción inválida.")


if __name__ == "__main__":
    menu()