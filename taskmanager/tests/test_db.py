import os
import sys
import unittest
from unittest.mock import patch

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from core.db import get_db_config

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


if __name__ == "__main__":
    unittest.main()
