'''
Для вариантов с 16 до последнего (Вариант 21).
7. Исходный текстовый файл klinika.txt содержит поля: фамилия пациента, пол,
возраст, место проживания (город), диагноз.
Нужно написать программу на Python, которая будет выбирать из файла и выводить
на экран следующую информацию:
Количество пациентов младше Y лет из города X (значения Y и X вводятся
с консоли).
'''


# Функция для чтения данных из файла
def read_patients(filename):
    patients = []
    with open(filename, 'r', encoding='utf-8') as file:
        for line in file:
            # Разделяем строку на поля
            surname, gender, age, city, diagnosis = line.strip().split()
            age = int(age)  # Преобразуем возраст в число
            patients.append(
                {
                    'surname': surname,
                    'gender': gender,
                    'age': age,
                    'city': city,
                    'diagnosis': diagnosis,
                }
            )
    return patients


# Функция для подсчета пациентов
def count_patients(patients, city, max_age):
    count = 0
    for patient in patients:
        if patient['city'] == city and patient['age'] < max_age:
            count += 1
    return count


def main():
    # Чтение данных из файла
    patients = read_patients('klinika.txt')

    # Ввод данных с консоли
    city = input('Введите город (X): ')
    max_age = int(input('Введите максимальный возраст (Y): '))

    # Подсчет пациентов
    result = count_patients(patients, city, max_age)

    print(f'Количество пациентов младше {max_age} лет из города {city}: {result}')


if __name__ == '__main__':
    main()
