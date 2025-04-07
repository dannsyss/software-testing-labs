'''
3. Рассчитайте медиану суммы транзакций по полю amount из таблицы transactions по
строкам, отсортированным по полю amount в порядке убывания, и из которых удалены
дублирующиеся по столбцам [mcc_code, tr_type] строки, причём при удалении
соответствующих дублей остаются только последние из дублирующихся строк
(keep='last').
'''

import pandas as pd

transactions = pd.read_csv('data/transactions.csv', sep=',', nrows=500000)

# Удаление дубликатов по полям [mcc_code, tr_type], оставляя последние вхождения
transactions_cleaned = transactions.drop_duplicates(
    subset=['mcc_code', 'tr_type'], keep='last'
)

# Сортировка по amount в порядке убывания
transactions_sorted = transactions_cleaned.sort_values('amount', ascending=False)

# Расчет медианы
median_amount = transactions_sorted['amount'].median()

print(f'Медиана суммы транзакций после обработки: {median_amount}')
