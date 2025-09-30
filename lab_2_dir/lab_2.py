import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Генерация данных
x1_val = np.linspace(1, 10, 21)
x2_val = np.linspace(1, 10, 21)
X1, X2 = np.meshgrid(x1_val, x2_val)
Y = 5 * np.log(X1) * np.log(2 * X2)

df = pd.DataFrame({
    'x1': X1.flatten(),
    'x2': X2.flatten(),
    'y': Y.flatten()
})

df.to_csv('gen_data.csv', index=False)
print("CSV-файл 'gen_data.csv' сгенерирован.")

# Открытие файла
df = pd.read_csv('gen_data.csv')
print(f"Данные загружены: {len(df)} строк.")

# Генерация графиков
# Y(X1) X2 - константа
x2_const = df['x2'].mean()
plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
m_x2 = df['x2'] == x2_const
plt.scatter(df.loc[m_x2, 'x1'], df.loc[m_x2, 'y'], color='purple', s=20, label='Точки y(x1)')
plt.xlabel('X1')
plt.ylabel('Y')
plt.title(f'y(x1) при x2 = {x2_const:.1f}')
plt.grid(True)
plt.legend()

# Y(X2) X1 - константа
x1_const = df['x1'].mean()
plt.subplot(1, 2, 2)
m_x1 = df['x1'] == x1_const
plt.scatter(df.loc[m_x1, 'x2'], df.loc[m_x1, 'y'], color='blue', s=20, label='Точки y(x2)')
plt.xlabel('X2')
plt.ylabel('Y')
plt.title(f'y(x2) при x1 = {x1_const:.1f}')
plt.grid(True)
plt.legend()

# Вывод графиков на экран
plt.tight_layout()
plt.show()

# Вывод среднего, минимального и максимального для каждого столбца
print("\nСтатистика по столбцам:")
for col in ['x1', 'x2', 'y']:
    mean_val = df[col].mean()
    min_val = df[col].min()
    max_val = df[col].max()
    print(f"{col}: "
          f"\n Минимальное = {min_val:.4f} "
          f"\n Среднее = {mean_val:.4f} "
          f"\n Максимальное = {max_val:.4f}")

# Сохранение строк, где x1 < среднего x1 или x2 < среднего x2
mean_x1 = df['x1'].mean()
mean_x2 = df['x2'].mean()
filtered_df = df[(df['x1'] < mean_x1) | (df['x2'] < mean_x2)]
filtered_df.to_csv('new_data.csv', index=False)
print(f"\nНовый CSV 'new_data.csv' сохранён ({len(filtered_df)} строк, условие: x1 < {mean_x1:.4f} ИЛИ x2 < {mean_x2:.4f}).")

# Построение Y(X1, X2)
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')
ax.scatter(df['x1'], df['x2'], df['y'], color='orange', s=30)
ax.set_xlabel('x1')
ax.set_ylabel('x2')
ax.set_zlabel('y')
ax.set_title('y(x1, x2) = 5 * log(x1) * log(2*x2)')
plt.show()