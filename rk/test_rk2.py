import unittest
from rk1 import (ending_ov, averages, starting_a, procedures,
                 databases, deployments)


class QueryTests(unittest.TestCase):
    def test_suffix_and_primary_database(self):
        self.assertEqual(ending_ov(procedures, databases), [
            ("Поиск_заказов", "Архив"), ("Учёт_товаров", "Склад")])

    def test_average_order(self):
        self.assertEqual(averages(procedures, databases), [
            ("Склад", 8), ("Архив", 15.5), ("Аналитика", 24)])

    def test_shared_procedure(self):
        self.assertEqual(starting_a(procedures, databases, deployments), {
            "Архив": ["Поиск_заказов", "Очистка_истории"],
            "Аналитика": ["Расчёт_прибыли", "Поиск_заказов"]})


if __name__ == "__main__":
    unittest.main(verbosity=2)
