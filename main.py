import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("titanic.csv")

#Difference beetween male and woman
sesso=df["Sex"].value_counts(ascending=True)

bar1 = plt.bar(sesso.index, sesso.values, color="red", edgecolor="black")
plt.bar_label(bar1) #Aggiunge i numeri sopra le colonne

plt.title("Persone sul titanic")
plt.ylabel("N di persone")

plt.show()



#Peopple who survived vs people who died
sopravvissuti = df[df["Survived"] == 1]
morti = df[df["Survived"] == 0]

bar2 = plt.bar(["Morti", "Sopravvissuti"], [len(morti), len(sopravvissuti)], edgecolor="black") #Prendo la lunghezza (i numeri) della colonna survived, ognuno con le corrispettive condizioni.
plt.bar_label(bar2)

plt.title("Numero di morti e sopravvissuti")
plt.ylabel("Numero")

plt.show()



#Differenza di morti tra maschi e femmine
maschi = df[df["Sex"] == "male"]
femmine = df[df["Sex"] == "female"]

morti_maschi = df[(df["Sex"] == "male") &
                  (df["Survived"] == 0)]

morti_femmine = df[(df["Sex"] == "female") &
                  (df["Survived"] == 0)]


figure, axes = plt.subplots(1,2)
bar3 = axes[0].bar(["Maschi", "Morti"], [len(maschi), len(morti_maschi)], color="orange", edgecolor="black")
axes[0].bar_label(bar3)
axes[0].set_title("Numero di morti tra i maschi")
axes[0].set_ylabel("Numero")
plt.tight_layout()

bar4 = axes[1].bar(["Femmine", "Morti"], [len(femmine), len(morti_femmine)], color="green", edgecolor="black")
axes[1].bar_label(bar4)
axes[1].set_title("Numero di morti tra le femmine")
axes[1].set_ylabel("Numero")
plt.tight_layout()


plt.show()