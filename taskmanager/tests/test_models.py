import os
import sys
import unittest

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from core.exceptions import ValidationError
from core.models import Admin, Task, User

class ModelTests(unittest.TestCase):
    def test_admin_inherits_user(self):
        admin = Admin(1, "Carlo", "carlo@mail.com")

        self.assertIsInstance(admin, User)
        self.assertEqual(admin.role, "admin")
        self.assertEqual(
            admin.to_dict(),
            {
                "id": 1,
                "name": "Carlo",
                "email": "carlo@mail.com",
                "role": "admin",
            },
        )

    def test_user_raises_for_invalid_email(self):
        with self.assertRaises(ValidationError):
            User(1, "Carlo", "correo-invalido")

    def test_task_raises_for_empty_title(self):
        with self.assertRaises(ValidationError):
            Task(1, "", "Descripcion")


if __name__ == "__main__":
    unittest.main()
