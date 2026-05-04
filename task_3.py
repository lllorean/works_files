files = ['file1.txt', 'file2.txt', 'file3.txt']

with open('resource/combined.txt', 'w', encoding='utf-8') as outfile:
    for filename in files:
        try:
            with open(f'resource/{filename}', 'r', encoding='utf-8') as infile:
                content = infile.read()
            outfile.write(f"=== Содержимое {filename} ===\n")
            outfile.write(content)
            if not content.endswith('\n'):
                outfile.write('\n')
            outfile.write("\n")
        except FileNotFoundError:
            outfile.write(f"=== Содержимое {filename} ===\nФайл не найден.\n\n")

print("Результат в resource/combined.txt")