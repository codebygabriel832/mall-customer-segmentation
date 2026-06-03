import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('data/Mall_Customers.csv')

print(data.describe())
print(data.info())
print(data.isnull().sum())

plt.hist(data['Age'])
plt.title('Age')
plt.show()

plt.hist(data['Annual Income (k$)'])
plt.title('Annual Income (k$)')
plt.show()

plt.hist(data['Spending Score (1-100)'])
plt.title('Spending Score (1-100)')
plt.show()