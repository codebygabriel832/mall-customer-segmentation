import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

data = pd.read_csv('outputs/results/customers_scaled_data.csv')
data.drop('CustomerID',axis = 1, inplace=True)
Random_state = 42 

k_range = range(1, 15)
sse = []
for k in k_range:
    km = KMeans(n_clusters=k, random_state=Random_state)
    km.fit(data)
    sse.append(km.inertia_)

plt.plot(k_range,sse)
optimal_k = 5
plt.axvline(x=optimal_k, 
            linestyle='--', 
            color='red',
            ymin=0.0,
            ymax=0.35, 
            label=f'Optimal K = {optimal_k}')

plt.xlabel('K')
plt.ylabel('Sum of Squared error')
plt.title('Elbow Method for Optimal Number of Customer Segemtation')
plt.legend()
plt.savefig('outputs/plots/elbow_curve.png')
