'''
Для нечётных вариантов (Вариант 21).
4. Используя генератор списка сгенерировать и вывести на печать в консоль список,
который содержит:
Списки целых чисел от 1 до 5 и их степени от 1 до 4.
'''

result = []

for power in range(1, 5):
    temp_list = []
    for num in range(1, 6):
        temp_list.append((num, num**power))
    result.append(temp_list)

for i, sublist in enumerate(result, start=1):
    print(f'Степень {i}: {sublist}')
