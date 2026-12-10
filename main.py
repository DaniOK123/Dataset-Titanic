import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("titanic.csv")

# 1 Number of passenger beetween males and womans
sesso=df["Sex"].value_counts(ascending=True)

bar1 = plt.bar(sesso.index, sesso.values, color="red", edgecolor="black")
plt.bar_label(bar1) #Aggiunge i numeri sopra le colonne

plt.title("Number of passengers on the Titanic")
plt.ylabel("Number of people")

plt.show()



# 2 Number of survivors vs number of dead
sopravvissuti = df[df["Survived"] == 1]
morti = df[df["Survived"] == 0]

bar2 = plt.bar(["Dead", "Survivors"], [len(morti), len(sopravvissuti)], edgecolor="black") #Prendo la lunghezza (i numeri) della colonna survived, ognuno con le corrispettive condizioni.
plt.bar_label(bar2)

plt.title("Number of survivors vs Number of dead")
plt.ylabel("Number")

plt.show()



# 3 Number of dead and number of survivors beetween males and women's
maschi = df[df["Sex"] == "male"]
femmine = df[df["Sex"] == "female"]

morti_maschi = df[(df["Sex"] == "male") &
                  (df["Survived"] == 0)]

morti_femmine = df[(df["Sex"] == "female") &
                  (df["Survived"] == 0)]


figure, axes = plt.subplots(1,2)
bar3 = axes[0].bar(["Males", "Dead"], [len(maschi), len(morti_maschi)], color="orange", edgecolor="black")
axes[0].bar_label(bar3)
axes[0].set_title("Number of dead male")
axes[0].set_ylabel("Number")
plt.tight_layout()

bar4 = axes[1].bar(["Women's", "Dead"], [len(femmine), len(morti_femmine)], color="green", edgecolor="black")
axes[1].bar_label(bar4)
axes[1].set_title("Number of dead women's")
axes[1].set_ylabel("Number")
plt.tight_layout()

plt.show()


# 4 Age of passenger x number of passenger
persone = df["Age"]
hist1 = plt.hist(persone, bins=16, color="green", edgecolor="black")

plt.title("Age of the passengers")
plt.xlabel("Age")
plt.ylabel("Number of passengers")
plt.yticks(np.arange(0, 130, 10))   # un numero ogni 10, da 0 a 120
plt.bar_label(hist1[2]) # per vedere i numeri sopra le barre

plt.show()


#5 Class type beetwen passengers.
prima_classe = df[df["Pclass"] == 1]
seconda_classe = df[df["Pclass"] == 2]
terza_classe = df[df["Pclass"] == 3]
passenger_id = df["PassengerId"]

class_bar = plt.bar(["First Class", "Second Class", "Third Class", "All Passengers"], [len(prima_classe), len(seconda_classe), len(terza_classe), len(passenger_id)])

plt.title("Class type beetwen passengers")
plt.xlabel("Class type")
plt.ylabel("Number of passenger")
plt.yticks(np.arange(0, 910, 50))
plt.bar_label(class_bar)

plt.show()


#6 Number of survivors in relation of classes.
prima_classe_vivi = df[(df["Pclass"] == 1) & (df["Survived"] == 1)]
seconda_classe_vivi = df[(df["Pclass"] == 2) & (df["Survived"] == 1)]
terza_classe_vivi = df[(df["Pclass"] == 3) & (df["Survived"] == 1)]

prima_classe = df[df["Pclass"] == 1]
seconda_classe = df[df["Pclass"] == 2]
terza_classe = df[df["Pclass"] == 3]

figure, axes = plt.subplots(1,3)

bar_prima_classe_vivi = axes[0].bar(["First Class Survivors", "Passengers in First Class"], [len(prima_classe_vivi), len(prima_classe)])
axes[0].bar_label(bar_prima_classe_vivi)
axes[0].set_title("Number of Survivors in First Class")
axes[0].set_ylabel("Numbers")
axes[0].set_yticks(np.arange(0, 240, 20))


bar_seconda_classe_vivi = axes[1].bar(["Second Class Survivors",  "Passengers in Second Class"], [len(seconda_classe_vivi), len(seconda_classe)])
axes[1].bar_label(bar_seconda_classe_vivi)
axes[1].set_title("Number of Survivors in Second Class")
axes[1].set_ylabel("Numbers")
axes[1].set_yticks(np.arange(0, 220, 20))


bar_terza_classe_vivi = axes[2].bar(["Third Class Survivors",  "Passengers in Third Class"], [len(terza_classe_vivi), len(terza_classe)])
axes[2].bar_label(bar_terza_classe_vivi)
axes[2].set_title("Number of Survivors in Third Class")
axes[2].set_ylabel("Numbers")
axes[2].set_yticks(np.arange(0, 550, 50))

plt.show()