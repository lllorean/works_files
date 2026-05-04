word = input("Введите слово для поиска: ").strip().lower()

with open('resource/text.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

found_lines = []
count = 0

for i, line in enumerate(lines, 1):
    line_lower = line.lower()
    if word in line_lower:
        found_lines.append(i)
        count += line_lower.count(word)

print(f"Найден ли слово: {'Да' if count > 0 else 'Нет'}")
print(f"Сколько раз встречается: {count}")
print(f"В строках: {found_lines}")

with open('resource/search_results.txt', 'w', encoding='utf-8') as f:
    f.write(f"Поиск слова: {word}\n")
    f.write(f"Найдено: {'Да' if count > 0 else 'Нет'}\n")
    f.write(f"Количество вхождений: {count}\n")
    f.write(f"Строки: {found_lines}\n")