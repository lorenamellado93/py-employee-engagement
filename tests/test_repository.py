import os
import json
import unittest
import tempfile
import shutil
from src.persistence.repository import EmployeeRepository
from src.models.employee import Employee

class TestEmployeeRepository(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.mkdtemp()
        self.test_file = os.path.join(self.test_dir, "test_empleados.json")

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def test_repository_save_and_load(self):
        repo = EmployeeRepository(self.test_file)
        employees = [
            Employee(id=1, nombre="Test User", cargo="Dev", contratos=[])
        ]
        
        repo.save_all(employees)
        
        self.assertTrue(os.path.exists(self.test_file))
        
        loaded_employees = repo.load_all()
        self.assertEqual(len(loaded_employees), 1)
        self.assertEqual(loaded_employees[0].nombre, "Test User")
        self.assertEqual(loaded_employees[0].id, 1)

    def test_repository_load_empty(self):
        repo = EmployeeRepository(self.test_file)
        loaded = repo.load_all()
        self.assertEqual(loaded, [])

    def test_repository_invalid_json(self):
        with open(self.test_file, 'w') as f:
            f.write("invalid json")
        
        repo = EmployeeRepository(self.test_file)
        self.assertEqual(repo.load_all(), [])

if __name__ == '__main__':
    unittest.main()
