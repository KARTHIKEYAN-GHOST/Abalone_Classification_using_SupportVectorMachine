from sklearn.svm import SVC
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df=pd.read_csv('/content/abalone.csv')
print(df.info())

gp=df.groupby('Rings')['Diameter'].sum()
gp.plot.bar()
plt.show()

x=df.drop('Sex', axis=1)
y=df['Sex']
x_tr,x_te,y_tr,y_te=train_test_split(x,y,random_state=15)
model=SVC()
model.fit(x_tr,y_tr)
y_pred=model.predict(x_te)
acc=accuracy_score(y_te,y_pred)
print(acc)