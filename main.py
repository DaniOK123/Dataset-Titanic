import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("titanic.csv")

#Dividiamo tra maschi e femmine
male=df["Sex"].value_counts(ascending=True)

plt.barh(male.index, male.values, color="red", edgecolor="black")
plt.title("Persone sul titanic")
plt.ylabel("Differenza tra maschi e femmine")
plt.xlabel("N di persone")

plt.show()

#