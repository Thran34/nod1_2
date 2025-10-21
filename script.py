import kagglehub
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

path = kagglehub.dataset_download("farzadnekouei/gold-price-10-years-20132023")
csv_file = path + "/Gold Price (2013-2023).csv"

data = pd.read_csv(csv_file)
data['Date'] = pd.to_datetime(data['Date'])

numeric_cols = ['Price', 'Open', 'High', 'Low', 'Vol.', 'Change %']

for col in ['Price', 'Open', 'High', 'Low']:
    data[col] = data[col].str.replace(',', '').astype(float)

data['Vol.'] = data['Vol.'].str.replace('K','').astype(float) * 1000
data['Change %'] = data['Change %'].str.replace('%','').astype(float)

print("Podstawowe informacje o danych:")
print(data.info())

print("\nStatystyki opisowe kolumn numerycznych:")
print(data[numeric_cols].describe())

plt.figure(figsize=(12,6))
plt.plot(data['Date'], data['Price'], color='gold')
plt.title('Zmiana cen złota w latach 2013-2023')
plt.xlabel('Data')
plt.ylabel('Cena złota')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(12,6))
annual_avg = data.groupby(data['Date'].dt.year)['Price'].mean()
annual_avg.plot(kind='bar', color='purple')
plt.title('Średnia roczna cena złota')
plt.xlabel('Rok')
plt.ylabel('Średnia cena')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

annual_min = data.groupby(data['Date'].dt.year)['Low'].min()
annual_max = data.groupby(data['Date'].dt.year)['High'].max()

plt.figure(figsize=(12,6))
plt.plot(annual_min.index, annual_min.values, marker='o', label='Najniższa cena')
plt.plot(annual_max.index, annual_max.values, marker='o', label='Najwyższa cena')
plt.fill_between(annual_min.index, annual_min.values, annual_max.values, color='gold', alpha=0.2)
plt.title('Najniższa i najwyższa cena złota w poszczególnych latach')
plt.xlabel('Rok')
plt.ylabel('Cena złota')
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(12,6))
plt.bar(data['Date'], data['Vol.'], color='blue')
plt.title('Wolumen transakcji na złocie w czasie')
plt.xlabel('Rok')
plt.ylabel('Wolumen (szt./K)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()