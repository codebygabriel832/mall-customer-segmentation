import matplotlib.pyplot as plt
import seaborn as srb
import numpy as np
import pandas as pd

customers_df = pd.read_csv('data/customers_unscaled_clusterd_data.csv')
centroid_df = pd.read_csv('data/clustered_centruiods.csv')
Random_state = 42
#print(customers_df.columns)
# Colors for clusters
colors = ['red', 'blue', 'green', 'purple', 'orange']
clusters = list(range(customers_df['Cluster'].nunique()))
# for cluster in clusters:
#     cluster_data = customers_df[customers_df['Cluster'] == cluster]
#     plt.scatter(
#         cluster_data['Annual Income (k$)'],
#         cluster_data['Spending Score (1-100)'],
#         c=colors[cluster],
#         label = f'cluster {cluster}'
#     )
# plt.title('Customer Segmentation by Annual Income and Spending Score')
# plt.xlabel('Annual Income(k$)')
# plt.ylabel('Spending Score(1-100)')
# plt.legend()
# plt.grid()
# plt.savefig('plots/income_vs_spending_cluster.png')


#plot2
# for cluster in clusters:
#     cluster_data = customers_df[customers_df['Cluster'] == cluster]
#     plt.scatter(
#         cluster_data['Age'],
#         cluster_data['Spending Score (1-100)'],
#         c=colors[cluster],
#         label = f'cluster {cluster}'
#     )
# plt.title('Customer Segmentation by Age and Spending Score')
# plt.xlabel('Age')
# plt.ylabel('Spending Score(1-100)')
# plt.legend()
# plt.grid()
# plt.savefig('plots/age_vs_spending_cluster.png')

# #plot3
# for cluster in clusters:
#     cluster_data = customers_df[customers_df['Cluster'] == cluster]
#     plt.scatter(
#         cluster_data['Age'],
#         cluster_data['Annual Income (k$)'],
#         c=colors[cluster],
#         label = f'cluster {cluster}'
#     )
# plt.title('Customer Segmentation by Age and Annual Income')
# plt.xlabel('Age')
# plt.ylabel('Annual Income (k$)')
# plt.legend()
# plt.grid()
# plt.savefig('plots/age_vs_annual_income.png')

#plot4
# clusters_count = customers_df['Cluster'].value_counts().sort_index()
# print(clusters_count)
# bars = plt.bar(
#         clusters,
#         clusters_count.values,
#         color = colors,
#         )
# for bar in bars: 
#        height = bar.get_height()
#        plt.text(
#         bar.get_x() + bar.get_width() / 2,   
#         height + 1,                           
#         str(int(height)),                     
#         ha='center',                         
#         va='bottom',                          
#         fontweight='bold'                     
#     )
# plt.title('Number of Customer per Cluster')
# plt.xlabel('Cluster')
# plt.ylabel('Number of Customers')
# plt.legend()
# plt.grid()
# plt.savefig('plots/number_of_customers_per_cluster.png')

