'''
2. Считайте в переменные tr_mcc_codes и transactions из одноимённых таблиц из папки data.
Для таблицы transactions используйте только первые n=500000 строк. Обратите внимание
на разделители внутри каждого из файлов – они могут различаться. Проверьте
содержимое созданных датафреймов.
'''

import pandas as pd

# Чтение данных из файлов
tr_mcc_codes = pd.read_csv('data/tr_mcc_codes.csv', sep=';')
transactions = pd.read_csv('data/transactions.csv', sep=',', nrows=500000)

# Проверка содержимого
print(tr_mcc_codes.head())
print(transactions.head())
