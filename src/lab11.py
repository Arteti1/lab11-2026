from pathlib import Path
import pandas as pd

# Завдання для всіх варіантів
# 1. Завантаження даних з файлу data/sales_data.csv у DataFrame
ROOT_DIR = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT_DIR / 'data' / 'sales_data.csv', parse_dates=['date'])

# 2. Первинний аналіз даних
print("Перші 5 рядків:")
print(df.head())
print("\nОстанні 5 рядків:")
print(df.tail())
print("\nЗагальна інформація:")
df.info()
print("\nСтатистичні характеристики:")
print(df.describe())

# Варіант 11
# 1. Вибрати рядки, де кількість quantity більша за 3
filtered_df = df[df['quantity'] > 3]
print("\nВідфільтровані дані (quantity > 3):")
print(filtered_df)

# 2. Відсортувати дані за датою date у порядку зростання
sorted_df = df.sort_values(by='date', ascending=True)
print("\nВідсортовані дані за датою (зростання):")
print(sorted_df)

# 3. Згрупувати дані за store_id та обчислити середню кількість quantity товарів у замовленні
grouped_df = df.groupby('store_id')['quantity'].mean().reset_index()
print("\nСередня кількість товарів (quantity) для кожного магазину:")
print(grouped_df)

# 4. Додати стовпець quarter, який містить номер кварталу на основі дати date
df['quarter'] = df['date'].dt.quarter
print("\nДані з новим стовпцем quarter:")
print(df)

# 5. Видалити стовпці order_id та product_id
df_after_drop = df.drop(columns=['order_id', 'product_id'])
print("\nДані після видалення стовпців order_id та product_id:")
print(df_after_drop)

# 6. Замінити пропущені значення в price на середнє значення
df['price'] = df['price'].fillna(df['price'].mean())
print("\nДані після заповнення пропущених значень в price середнім значенням:")
print(df)

# 7. Створити зведену таблицю: рядки - store_id, стовпці - quarter, комірки - сума price
pivot_table = df.pivot_table(values='price', index='store_id', columns='quarter', aggfunc='sum')
print("\nЗведена таблиця (сума price за магазинами та кварталами):")
print(pivot_table)
