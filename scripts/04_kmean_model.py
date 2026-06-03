import pandas as pd
import numpy as np
from sklearn.cluster import KMeans

scaled_data = pd.read_csv('outputs/results/customers_scaled_data.csv')
unscaled_data = pd.read_csv('outputs/results/customers_unscaled_data.csv')
Random_state = 42
optimal_k = 5

km = KMeans(n_clusters=optimal_k, random_state=Random_state)
y_predicted = km.fit_predict(scaled_data[['Annual Income (k$)', 'Age', 'Spending Score (1-100)']])

unscaled_data['Cluster'] = y_predicted

# scaled_data['Cluster'] = y_predicted

labels = km.labels_

unique_clusters, counts = np.unique(labels, return_counts=True)

for cluster, count in zip(unique_clusters, counts):
    print(f"Cluster {cluster} → {count} customers")

centroids = km.cluster_centers_
#print(centroids)

feature_names = ['Annual Income (k$)', 'Age', 'Spending Score (1-100)']

centroids_df = pd.DataFrame(
    centroids,
    columns = feature_names
)

centroids_df.index = [f'Cluster {i}' for i in range(len(centroids_df))]

print(centroids_df)

centroids_df.to_csv('outputs/results/clustered_centruiods.csv', index = False)
unscaled_data.to_csv('outputs/results/customers_unscaled_clusterd_data.csv', index=False)