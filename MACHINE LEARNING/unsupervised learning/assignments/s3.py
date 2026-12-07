import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import NearestNeighbors
from sklearn.cluster import KMeans

df=pd.read_csv('MACHINE LEARNING/unsupervised learning/class work/Wholesale customers data.csv')
print(df.info())
X=df[['Fresh','Milk','Grocery','Frozen','Detergents_Paper','Delicassen']]
# print(X)

scaler=StandardScaler()
X=scaler.fit_transform(X)
model=DBSCAN(eps=0.5,
             min_samples=5)

labels = model.fit_predict(X)

cluster_point=X[labels!=-1]
noise_point=X[labels==-1]

#graph
plt.figure(figsize=(10,10))
plt.scatter(cluster_point[:,0],
            cluster_point[:,1],
            c=labels[labels!=-1],
            cmap='viridis',
            s=60,
            label="Clusters",
            alpha=0.5)

# noise  point  : 
plt.scatter(
    noise_point[:,0],
    noise_point[:,1],
    c='red',
    s=60,
    label="noise"
)
plt.title("DBSCAN Clusters")
plt.legend()
plt.show()

# count customers in each cluster :
df['Cluster'] =labels
df.groupby('Cluster').size()
print("total  cluster and  there values : ",df.groupby('Cluster').size())

# count noise points :
print("noise  point  are  : ",df[df['Cluster']==-1].shape[0])