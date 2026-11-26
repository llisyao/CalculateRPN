"""Тесты для калькулятора арифметических выражений."""

import unittest

from main import calculate_rpn, convert_to_rpn, tokenize


class TestRpn(unittest.TestCase):
    """Тесты для функций tokenize, convert_to_rpn и calculate_rpn."""

    def test_tokenize_with_spaces(self):
        """Выражение с пробелами."""
        self.assertEqual(tokenize("3 + 4"), ['3', '+', '4'])

    def test_tokenize_without_spaces(self):
        """Выражение без пробелов."""
        self.assertEqual(tokenize("3+4"), ['3', '+', '4'])

    def test_tokenize_bad_symbol(self):
        """Недопустимый символ."""
        with self.assertRaises(ValueError):
            tokenize("3 $ 4")

    def test_rpn_priority(self):
        """Умножение раньше сложения."""
        self.assertEqual(convert_to_rpn("3 + 4 * 2"),
                         ['3', '4', '2', '*', '+'])

    def test_rpn_parentheses(self):
        """Скобки меняют порядок."""
        self.assertEqual(convert_to_rpn("(3 + 4) * 2"),
                         ['3', '4', '+', '2', '*'])

    def test_rpn_extra_bracket(self):
        """Лишняя закрывающая скобка."""
        with self.assertRaises(ValueError):
            convert_to_rpn("3 + 4)")

    def test_rpn_missing_bracket(self):
        """Незакрытая скобка."""
        with self.assertRaises(ValueError):
            convert_to_rpn("(3 + 4")

    def test_calc_plus_mul(self):
        """Сложение и умножение."""
        self.assertEqual(calculate_rpn(convert_to_rpn("3 + 4 * 2")), 11)

    def test_calc_parentheses(self):
        """Выражение со скобками."""
        self.assertEqual(calculate_rpn(convert_to_rpn("(3 + 4) * 2")), 14)

    def test_calc_minus_order(self):
        """Вычитание слева направо."""
        self.assertEqual(calculate_rpn(convert_to_rpn("10 - 2 - 3")), 5)

    def test_calc_division(self):
        """Деление."""
        self.assertEqual(
            calculate_rpn(
                convert_to_rpn("3 + 4 * 2 / (1 - 5)")), 1)

    def test_calc_decimal(self):
        """Дробные числа."""
        self.assertEqual(calculate_rpn(convert_to_rpn("2.5 * 2")), 5)

    def test_calc_no_spaces(self):
        """Без пробелов."""
        self.assertEqual(calculate_rpn(convert_to_rpn("(3+4)*2")), 14)

    def test_calc_division_by_zero(self):
        """Деление на ноль."""
        with self.assertRaises(ZeroDivisionError):
            calculate_rpn(convert_to_rpn("1 / 0"))

    def test_calc_not_enough_operands(self):
        """Не хватает операндов."""
        with self.assertRaises(ValueError):
            convert_to_rpn("3 +")

    def test_unary_minus_at_start(self):
        """Унарный минус в начале не поддерживается."""
        with self.assertRaises(ValueError):
            convert_to_rpn("-5 + 3")

    def test_unary_minus_after_operator(self):
        """Унарный минус после оператора."""
        with self.assertRaises(ValueError):
            convert_to_rpn("3 * -2")

    def test_two_numbers_in_row(self):
        """Пропущен оператор."""
        with self.assertRaises(ValueError):
            convert_to_rpn("3 4 + 5")

    def test_double_operator(self):
        """Два оператора подряд."""
        with self.assertRaises(ValueError):
            convert_to_rpn("2 + + 3")

    def test_empty_brackets(self):
        """Пустые скобки."""
        with self.assertRaises(ValueError):
            convert_to_rpn("3 + ()")

    def test_no_operator_before_bracket(self):
        """Скобка сразу после скобки."""
        with self.assertRaises(ValueError):
            convert_to_rpn("(3)(4)")

    def test_empty_expression(self):
        """Пустая строка."""
        with self.assertRaises(ValueError):
            convert_to_rpn("   ")

    def test_error_message_is_readable(self):
        """Сообщение об ошибке понятное, а не 'list index out of range'."""
        with self.assertRaises(ValueError) as ctx:
            convert_to_rpn("-5 + 3")
        self.assertIn("операнд", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
