import math
def analyze(levels, threshold):
    # Инициализация переменных
    min_level = levels[0]
    max_level = levels[0]
    total_q = 0.0
    loud_seconds_count = 0
    first_loud = None
    last_loud = None
    current_fragment_start = None
    longest_fragment_start = None
    longest_fragment_end = None
    longest_fragment_length = 0
    current_fragment_q_sum = 0.0
    best_fragment_q_sum = 0.0
    n = len(levels)
    for i, level in enumerate(levels):
        # Расчёт q для текущей секунды
        q = 10 ** (level / 10)
        total_q += q
        # Поиск минимума и максимума
        if level < min_level:
            min_level = level
        if level > max_level:
            max_level = level
        # Проверка, является ли секунда громкой
        is_loud = level >= threshold
        if is_loud:
            # Учёт громкой секунды
            loud_seconds_count += 1
            # Первая громкая секунда
            if first_loud is None:
                first_loud = i
            # Последняя громкая секунда
            last_loud = i
            # Начало нового фрагмента или продолжение текущего
            if current_fragment_start is None:
                current_fragment_start = i
                current_fragment_q_sum = q
            else:
                current_fragment_q_sum += q
        else:
            # Конец текущего громкого фрагмента
            if current_fragment_start is not None:
                current_length = i - current_fragment_start
                # Обновление самого длинного фрагмента, если нужно
                if current_length > longest_fragment_length:
                    longest_fragment_length = current_length
                    longest_fragment_start = current_fragment_start
                    longest_fragment_end = i - 1
                    best_fragment_q_sum = current_fragment_q_sum
                # Сброс текущего фрагмента
                current_fragment_start = None
                current_fragment_q_sum = 0.0
    # Обработка фрагмента, который доходит до конца записи
    if current_fragment_start is not None:
        current_length = n - current_fragment_start
        if current_length > longest_fragment_length:
            longest_fragment_length = current_length
            longest_fragment_start = current_fragment_start
            longest_fragment_end = n - 1
            best_fragment_q_sum = current_fragment_q_sum
    # Эквивалентный уровень всей записи
    eq_level_record = 10 * math.log10(total_q / n)
    # Эквивалентный уровень самого длинного фрагмента
    if longest_fragment_length > 0:
        fragment_duration = longest_fragment_length
        eq_level_fragment = 10 * math.log10(best_fragment_q_sum / fragment_duration)
    else:
        eq_level_fragment = None
    return {
        'min_level': min_level,
        'max_level': max_level,
        'eq_level_record': eq_level_record,
        'loud_seconds_count': loud_seconds_count,
        'first_loud': first_loud,
        'last_loud': last_loud,
        'longest_fragment_start': longest_fragment_start,
        'longest_fragment_end': longest_fragment_end,
        'eq_level_fragment': eq_level_fragment
    }
def main():
    # Чтение входных данных
    threshold = float(input())
    levels_input = input().strip()
    # Проверка на пустую запись
    if not levels_input:
        print("Нет записи")
        return
    # Преобразование строки в список чисел
    levels = list(map(float, levels_input.split()))
    # Анализ данных
    result = analyze(levels, threshold)
    # Форматированный вывод результатов
    print(f"Уровень: от {result['min_level']:.1f} до {result['max_level']:.1f} дБ")
    print(f"Эквивалентный уровень записи: {result['eq_level_record']:.1f} дБ")
    print(f"Громких секунд: {result['loud_seconds_count']}")
    if result['first_loud'] is not None:
        print(f"Первая громкая секунда: {result['first_loud']}")
        print(f"Последняя громкая секунда: {result['last_loud']}")
        print(f"Самый длинный фрагмент: {result['longest_fragment_start']}-{result['longest_fragment_end']}")
        print(f"Эквивалентный уровень фрагмента: {result['eq_level_fragment']:.1f} дБ")
    else:
        print("Первая громкая секунда: нет")
        print("Последняя громкая секунда: нет")
        print("Самый длинный фрагмент: нет")
        print("Эквивалентный уровень фрагмента: нет")
if __name__ == "__main__":
    main()