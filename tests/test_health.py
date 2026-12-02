import unittest
from unittest.mock import patch

import psycopg
from fastapi import HTTPException

from main import health


class ReadinessTest(unittest.TestCase):
    @patch.dict("os.environ", {"DATABASE_URL": ""})
    def test_requires_binding(self):
        with self.assertRaises(HTTPException) as failure:
            health()
        self.assertEqual(failure.exception.status_code, 503)

    @patch.dict("os.environ", {"DATABASE_URL": "postgresql://test.invalid/db"})
    @patch("main.psycopg.connect")
    def test_queries_database(self, connect):
        self.assertEqual(health(), {"status": "ok"})
        connect.return_value.__enter__.return_value.execute.assert_called_once_with("SELECT 1")

    @patch.dict("os.environ", {"DATABASE_URL": "postgresql://test.invalid/db"})
    @patch("main.psycopg.connect", side_effect=psycopg.OperationalError("connection refused"))
    def test_connection_failure(self, _connect):
        with self.assertRaises(HTTPException) as failure:
            health()
        self.assertEqual(failure.exception.status_code, 503)
        self.assertEqual(failure.exception.detail, "Database unavailable")
