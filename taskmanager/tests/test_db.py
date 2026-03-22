import os
import sys
import unittest
from unittest.mock import patch

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from core.db import get_db_config
from db.queries import TASK_QUERIES, USER_QUERIES

class DatabaseConfigTests(unittest.TestCase):
    @patch.dict(
        os.environ,
        {
            "DB_HOST": "127.0.0.1",
            "DB_PORT": "5433",
            "DB_NAME": "demo_db",
            "DB_USER": "demo_user",
            "DB_PASSWORD": "secret",
        },
        clear=False,
    )
    def test_get_db_config_reads_environment_variables(self):
        self.assertEqual(
            get_db_config(),
            {
                "host": "127.0.0.1",
                "port": 5433,
                "dbname": "demo_db",
                "user": "demo_user",
                "password": "secret",
            },
        )

    def test_user_queries_define_crud_operations(self):
        self.assertEqual(
            sorted(USER_QUERIES.keys()),
            ["create", "delete", "get_all", "get_by_id", "update"],
        )
        self.assertIn("INSERT INTO users", USER_QUERIES["create"])
        self.assertIn("DELETE FROM users", USER_QUERIES["delete"])

    def test_task_queries_define_crud_operations(self):
        self.assertEqual(
            sorted(TASK_QUERIES.keys()),
            ["assign", "create", "delete", "get_all", "get_by_id", "update", "update_state"],
        )
        self.assertIn("INSERT INTO tasks", TASK_QUERIES["create"])
        self.assertIn("UPDATE tasks", TASK_QUERIES["assign"])
        self.assertIn("DELETE FROM tasks", TASK_QUERIES["delete"])


if __name__ == "__main__":
    unittest.main()
