import io
import os
import sys
import unittest
from unittest.mock import patch

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from core import main
from core.exceptions import DuplicateDataError, ValidationError

class MainMenuTests(unittest.TestCase):
    def run_menu(self, inputs):
        output = io.StringIO()
        with patch("builtins.input", side_effect=inputs), patch("sys.stdout", new=output):
            main.show_menu()
        return output.getvalue()

    def test_register_user_option(self):
        with patch("core.main.register_user", return_value={"id": 1, "name": "Carlo"}) as register_user:
            output = self.run_menu(["1", "Carlo", "carlo@mail.com", "administrador", "0"])

        register_user.assert_called_once_with("Carlo", "carlo@mail.com", "administrador")
        self.assertIn("Usuario registrado:", output)

    def test_list_users_option(self):
        users = [{"id": 1, "name": "Ana", "email": "ana@mail.com", "role": "colaborador"}]
        with patch("core.main.list_users", return_value=users) as list_users:
            output = self.run_menu(["2", "0"])

        list_users.assert_called_once_with()
        self.assertIn("Usuarios registrados:", output)
        self.assertIn("Ana", output)

    def test_get_user_option(self):
        user = {"id": 1, "name": "Ana", "email": "ana@mail.com", "role": "colaborador"}
        with patch("core.main.get_user", return_value=user) as get_user:
            output = self.run_menu(["3", "1", "0"])

        get_user.assert_called_once_with(1)
        self.assertIn("Detalle usuario:", output)
        self.assertIn("Ana", output)

    def test_create_task_option(self):
        task = {"id": 1, "title": "Preparar informe", "description": "Sprint", "state": "pending", "assigned_to": None}
        with patch("core.main.create_task", return_value=task) as create_task:
            output = self.run_menu(["4", "Preparar informe", "Sprint", "0"])

        create_task.assert_called_once_with("Preparar informe", "Sprint")
        self.assertIn("Tarea creada:", output)
    
    def test_list_tasks_option(self):
        tasks = [{"id": 1, "title": "Informe", "description": "Pendiente", "state": "pending", "assigned_to": None}]
        with patch("core.main.list_tasks", return_value=tasks) as list_tasks:
            output = self.run_menu(["5", "0"])

        list_tasks.assert_called_once_with()
        self.assertIn("Tareas en sistema:", output)
        self.assertIn("Informe", output)

    def test_get_task_option(self):
        task = {"id": 2, "title": "Informe", "description": "Pendiente", "state": "pending", "assigned_to": None}
        with patch("core.main.get_task", return_value=task) as get_task:
            output = self.run_menu(["6", "2", "0"])

        get_task.assert_called_once_with(2)
        self.assertIn("Detalle de tarea:", output)
        self.assertIn("Informe", output)

    def test_assign_task_option(self):
        updated_task = {"id": 2, "assigned_to": 1}
        with patch("core.main.assign_task", return_value=updated_task) as assign_task:
            output = self.run_menu(["7", "2", "1", "0"])

        assign_task.assert_called_once_with(2, 1)
        self.assertIn("Tarea asignada:", output)

    def test_update_task_state_option(self):
        updated_task = {"id": 2, "state": "en progreso"}
        with patch("core.main.update_state_task", return_value=updated_task) as update_state_task:
            output = self.run_menu(["8", "2", "en progreso", "0"])

        update_state_task.assert_called_once_with(2, "en progreso")
        self.assertIn("Estado actualizado:", output)

    def test_delete_task_option(self):
        with patch("core.main.delete_task", return_value=None) as delete_task:
            self.run_menu(["9", "3", "0"])

        delete_task.assert_called_once_with(3)

    def test_register_user_option_handles_duplicate_data(self):
        with patch("core.main.register_user", side_effect=DuplicateDataError("Ya existe un usuario con ese correo.")):
            output = self.run_menu(["1", "Carlo", "carlo@mail.com", "administrador", "0"])

        self.assertIn("Ya existe un usuario con ese correo.", output)

    def test_update_task_state_option_handles_invalid_state(self):
        with patch("core.main.update_state_task", side_effect=ValidationError("El estado no es válido.")):
            output = self.run_menu(["8", "2", "cerrada", "0"])

        self.assertIn("El estado no es válido.", output)


if __name__ == "__main__":
    unittest.main()
