# Plot the clusters
plt.scatter(df['Feature_1'], df['Feature_2'], c=df['Cluster'], cmap='viridis')
plt.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1], s=200, c='red', marker='X')  # cluster centers
plt.title('K-Means Clustering')
plt.xlabel('Feature_1')
plt.ylabel('Feature_2')
plt.show()
