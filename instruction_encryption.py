# ID успешной посылки: 162402157
# 1. Временная сложность O(n)?
# 2. Что означает в замечании под "объемный комментарий"? Когда один смысловой
# комментарий на много строк (исправил именно такой вариант)?
# Или же, к примеру, когда в рамках цикла или условного оператора
# на каждой строке комментарий?
# 3. К сожалению, пользоватся на contest нельзя импортами, могу не пройти
# по времени, поэтому сделал через распаковку, а не NamedTuple
def decrypt_message(instructions: str) -> str:
    """Функция по распаковки сокращенных инструкций.

    Args:
        instructions (str): Строка с сокращенной инструкцией для марсохода

    Returns:
        str: Возвращает строку после расшифровки в полном виде
    """
    # Левая точка интервала блока сокращенной инструкции
    left_point: list[int] = list()
    # Правая точка интервала блока сокращенной инструкции
    right_point: list[int] = list()
    # Количество символов множителя (индекс 2) для умножения на блок
    characters_count: list[int] = list()
    # Для отслеживания вложенности скобок (блоков)
    deep = 0
    # Строка множитель
    multiplier = ''
    # Строка для возврата, расшифрованная
    new_str: str = instructions

    for i in range(len(instructions)):
        # При закрытия блока заполнение правого индекса зависит от вложенности
        if instructions[i] == ']':
            if deep == 1 and right_point[len(right_point) - 1] is None:
                # Если остается один блок и который не имеет вложений
                right_point[len(right_point) - 1] = i
            else:
                right_point[deep - 1] = i
                # Когда есть вложенность, нужно уменьшать еще и глубину
                deep -= 1

        if instructions[i] == '[':
            # Добавляем левый индекс блока
            left_point.append(i)
            # Готовимся к тому, что встретиться правый индекс
            right_point.append(None)
            # Добавляем информацию о длине строки множителя
            characters_count.append(len(multiplier))
            multiplier = ''
            deep += 1

        # Число, воспринимаем, как множитель. Складываем потому что
        # может быть число из n-цифр
        if instructions[i] in [
                                '0', '1', '2', '3',
                                '4', '5', '6', '7',
                                '8', '9'
                            ]:
            multiplier += instructions[i]

    # Расшифровываем строки
    for i in range(len(characters_count)):
        # Подстрока блока из прешедшей строки,
        # в расшифрованной строке мы должны ее заменить
        substr = instructions[
                    left_point[i] - characters_count[i]:right_point[i] + 1
                ]
        # Подстрока которая получится после расшифровки
        new_substr = (
            int(substr[:characters_count[i]]) *
            substr[characters_count[i] + 1:-1]
        )

        new_str = new_str.replace(substr, new_substr)

    return new_str


if __name__ == '__main__':
    with open('input.txt', 'r') as file:
        instructions: str = file.readline()

    result = decrypt_message(instructions)

    with open('output.txt', 'w') as file:
        file.write(result)
