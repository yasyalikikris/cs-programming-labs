def resolve_pixel(voters):
    #Определяет символ пикселя по голосам станций. voters - словарь: станция -> символ (повторы уже схлопнуты). Возвращает символ большинства или "?".
    if not voters:
        return "?"
    counts = {}
    for symbol in voters.values():
        counts[symbol] = counts.get(symbol, 0) + 1
    symbol, best = max(counts.items(), key=lambda item: item[1])
    if best * 2 > len(voters):
        return symbol
    return "?"
def read_messages():
    #Читает входные данные и группирует сообщения по клеткам. Ключ - пара координат (row, col), значение - словарь станция -> символ: повторная передача от той же станции просто перезаписывает символ.
    height, width, total = map(int, input().split())
    pixels = {}
    for _ in range(total):
        row, col, station, symbol = input().split()
        key = (int(row), int(col))
        pixels.setdefault(key, {})[station] = symbol
    return height, width, pixels
def main():
    height, width, pixels = read_messages()
    cells = []
    for row in range(height):
        for col in range(width):
            voters = pixels.get((row, col), {})
            cells.append((row, col, resolve_pixel(voters), len(voters)))
    for row in range(height):
        print("".join(cells[row * width + col][2] for col in range(width)))
    #отбор пикселей на повторную передачу и сортировка очереди запросов
    requests = sorted(
        map(lambda cell: (cell[3], cell[0], cell[1]),
            filter(lambda cell: cell[2] == "?", cells)),
        key=lambda cell: (cell[0], cell[1], cell[2]),
    )
    if requests:
        print("Повторить:")
        for votes, row, col in requests:
            print(row, col, votes)
    else:
        print("Повторить: нет")
if __name__ == "__main__":
    main()