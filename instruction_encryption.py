# ID успешной посылки: 162338423
# Временная сложность O(n)?
def decrypt_message(instructions: str) -> str:
    """Функция по распаковки сокращенных инструкций.

    Args:
        instructions (str): Строка с сокращенной инструкцией для марсохода

    Returns:
        str: Возвращает строку после расшифровки в полном виде
    """
    # Храним интервалы окна подстрок (индексы 0 и 1) и количество символов
    # множителя (индекс 2) для умножения на блок
    blocks_data: list[int] = []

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
        # Если блок закрылся
        if instructions[i] == ']':
            # Для ситуации когда есть вложенные блоки 3[a2[c]] и
            # блок один 2[bc] - ситуация с заполнением правого интервала
            # различная
            if deep == 1 and blocks_data[len(blocks_data) - 1][1] == 0:
                # Если остается один блок и который не имеет вложений
                blocks_data[len(blocks_data) - deep][1] = i
            else:
                # Когда есть вложенность, нужно уменьшать глубину
                blocks_data[deep - 1][1] = i
                deep -= 1

        # В моменте когда понимаем, что начинается блок который нужно умножить,
        # добавляем в blocks_data информацию об левом интервале и
        # длине строки множителя
        if instructions[i] == '[':
            blocks_data.append([i, 0, len(multiplier)])
            multiplier = ''
            deep += 1

        # Если число, то воспринимаем, как множитель, складываем потому что
        # может быть число из n-цифр
        if instructions[i] in [
                                '0', '1', '2', '3',
                                '4', '5', '6', '7',
                                '8', '9'
                            ]:
            multiplier += instructions[i]

    # Когда мы знаем все наши блоки информации blocks_data и число на которое
    # нужно умножить, приступаем к расшифровке строки
    for indexes in blocks_data:
        # Подстрока блока из прешедшей строки,
        # в расшифрованной строке мы должны ее заменить
        substr = instructions[indexes[0] - indexes[2]:indexes[1] + 1]
        # Подстрока которая получится после расшифровки
        new_substr = int(substr[:indexes[2]]) * substr[indexes[2] + 1:-1]
        new_str = new_str.replace(substr, new_substr)

    return new_str


if __name__ == '__main__':
    with open('input.txt', 'r') as file:
        instructions: str = file.readline()

    result = decrypt_message(instructions)

    with open('output.txt', 'w') as file:
        file.write(result)
