# Create KMeans object with 2 clusters
kmeans = KMeans(n_clusters=2, random_state=0)

# Fit the model and predict cluster labels
df['Cluster'] = kmeans.fit_predict(df[['Feature_1', 'Feature_2']])
print(df)
