with open('resource/words.txt', 'r', encoding='utf-8') as f:
    words = [line.strip() for line in f if line.strip()]

with open('resource/sorted_alphabetically.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(sorted(words)))

with open('resource/sorted_by_length.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(sorted(words, key=len)))

with open('resource/sorted_reverse.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(sorted(words, reverse=True)))

print("Результаты сортировки сохранены в папку resource")