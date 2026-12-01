dna = input("Введите последовательность ДНК: ").upper()

length = len(dna)
count_a = dna.count("A")
count_t = dna.count("T")
count_g = dna.count("G")
count_c = dna.count("C")

print(f"\nПоследовательность в верхнем регистре: {dna}\n")
print("Подсчёт нуклеотидов:")
print(f"A: {count_a}")
print(f"T: {count_t}")
print(f"G: {count_g}")
print(f"C: {count_c}")
print(f"\nОбщая длина: {length} нуклеотидов")

if length > 0:
    print("\nПроцентное содержание:")
    print(f"A: {count_a / length * 100:.2f}%")
    print(f"T: {count_t / length * 100:.2f}%")
    print(f"G: {count_g / length * 100:.2f}%")
    print(f"C: {count_c / length * 100:.2f}%")