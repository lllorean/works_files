with open('resource/input.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

num_lines = len(lines)
num_words = sum(len(line.split()) for line in lines)

with open('resource/statistics.txt', 'w', encoding='utf-8') as f:
    f.write(f"Количество строк: {num_lines}\n")
    f.write(f"Количество слов: {num_words}\n")

print("Результат в resource/statistics.txt")