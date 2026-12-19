import mmap
 
def create_test_file(src):
    """Запись тестовых символьных данных в файл."""
    data = """Python — язык программирования.
Файлы можно обрабатывать методом отображения (mmap).
Алфавит и цифры: 123 abc XYZ.
Символьные данные: строки, литеры, литералы."""
    with open(src, "w", encoding="utf-8") as f:
        f.write(data)

def process_file(src, dst, key:str):
    """Чтение файла методом отображения, обработка, запись результата."""
    with open(src, "rb") as f:
        with mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as mm:
            text = mm.read().decode("utf-8")      # читает отображение целиком
 
    lines = text.splitlines()
    words = text.split()

    longest_line = max(lines, key=len)
    longest_word = max(words, key=len)
    
    # слова, начинающиеся с заданной буквы
    matching = [w for w in words if w.lower().startswith(key.lower())]
 
    # частота каждой буквы
    freq = {}
    for ch in text:
        if ch.isalpha():
            ch = ch.lower()
            freq[ch] = freq.get(ch, 0) + 1
 
    with open(dst, "w", encoding="utf-8") as f:
        f.write(f"Исходный файл: {src}\n")
        f.write(f"Количество строк: {len(lines)}\n")
        f.write(f"Количество слов: {len(words)}\n")
        f.write(f"Слов, начинающихся с буквы '{key}': {len(matching)}\n")
        if matching:
            f.write("Найденные слова: " + ", ".join(matching) + "\n")
        f.write(f"Самая длинная строка: {longest_line}\n")
        f.write(f"Самое длинное слово: {longest_word}\n")
        f.write("\nЧастота букв:\n")
        for ch in sorted(freq):
            f.write(f"  '{ch}' — {freq[ch]}\n")
 
if __name__ == "__main__":
    SRC, DST, KEY = "source.txt", "result.txt", "а"
    create_test_file(SRC)          # шаг 1: запись данных в файл
    process_file(SRC, DST, KEY)    # шаги 2–3: отображение и обработка
    print(open(DST, encoding="utf-8").read())  # шаг 4: конечный вывод в терминал
