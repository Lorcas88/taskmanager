import os
import sys
import unittest

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from core.models import Admin, User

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


if __name__ == "__main__":
    unittest.main()
