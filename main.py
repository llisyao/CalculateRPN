"""
Калькулятор арифметических выражений.

Поддерживает операции: +, -, *, /
Поддерживает скобки для изменения приоритета.
"""

import re

PRIORITY = {
    '+': 1,
    '-': 1,
    '*': 2,
    '/': 2,
}


def tokenize(line: str) -> list:
    """Разбивает строку на токены: числа, операторы, скобки."""
    tokens = re.compile(r'\d+(?:\.\d+)?|\S').findall(line)
    for token in tokens:
        if not (token[0].isdigit() or token in PRIORITY or token in '()'):
            raise ValueError("Недопустимый символ")
    return tokens


def validate(tokens: list) -> None:
    """
    Проверяет порядок токенов: операнд - оператор - операнд.

    Отлавливает ошибки вида:
    - пропущен оператор между числами
    - унарный минус (не поддерживается)
    - незакрытые скобки
    """
    if not tokens:
        raise ValueError("Пустое выражение")

    expect_operand = True
    depth = 0

    for token in tokens:
        if token[0].isdigit():
            if not expect_operand:
                raise ValueError("Пропущен оператор между числами")
            expect_operand = False

        elif token == '(':
            if not expect_operand:
                raise ValueError("Пропущен оператор перед скобкой")
            depth += 1

        elif token == ')':
            if expect_operand:
                raise ValueError("Пустые скобки или пропущен операнд")
            depth -= 1
            if depth < 0:
                raise ValueError("Лишняя закрывающая скобка")

        else:  # оператор
            if expect_operand:
                raise ValueError(
                    f"Пропущен операнд перед '{token}' "
                    "(унарные операции не поддерживаются)"
                )
            expect_operand = True

    if expect_operand:
        raise ValueError("Выражение не завершено: пропущен операнд")
    if depth:
        raise ValueError("Незакрытая скобка")


def convert_to_rpn(line: str) -> list:
    """Преобразует инфиксную запись в обратную польскую запись (ОПЗ)."""
    tokens = tokenize(line)
    validate(tokens)

    output = []
    stack = []

    for token in tokens:
        if token[0].isdigit():
            output.append(token)

        elif token == '(':
            stack.append(token)

        elif token == ')':
            while stack and stack[-1] != '(':
                output.append(stack.pop())
            stack.pop()

        else:
            while (stack and stack[-1] != '(' and
                   PRIORITY[stack[-1]] >= PRIORITY[token]):
                output.append(stack.pop())
            stack.append(token)

    while stack:
        output.append(stack.pop())

    return output


def calculate_rpn(rpn: list) -> float:
    """Вычисляет значение выражения в обратной польской записи."""
    if not rpn:
        raise ValueError("Пустое выражение")

    stack = []

    for token in rpn:
        if token in PRIORITY:
            if len(stack) < 2:
                raise ValueError("Некорректная запись: не хватает операндов")
            b = stack.pop()
            a = stack.pop()
            if token == '+':
                stack.append(a - b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            elif token == '/':
                stack.append(a / b)
        else:
            stack.append(float(token))

    if len(stack) != 1:
        raise ValueError("Некорректная запись: лишние операнды")

    return stack[0]


def main():
    """Главная функция: интерактивный цикл ввода-вычисления."""
    while True:
        user_input = input("Введите выражение: ").strip()
        if user_input in ('', 'q', 'quit', 'exit'):
            break
        try:
            rpn = convert_to_rpn(user_input)
            result = calculate_rpn(rpn)
        except (ValueError, ZeroDivisionError) as error:
            print(f"Ошибка: {error}")
        else:
            print(f"Обратная польская запись: {' '.join(rpn)}")
            print(f"Результат: {result: g}")


if __name__ == "__main__":
    main()



