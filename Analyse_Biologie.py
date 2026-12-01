
import numpy as np
import matplotlib.pyplot as plt

heures = np.array([0, 1, 2, 3, 4, 5])
cellules = np.array([100, 150, 210, 300, 430, 600])

print("Heures :", heures)
print("Cellules :", cellules)

croissance_moyenne = np.mean(np.diff(cellules))

print("Croissance moyenne :", croissance_moyenne)

plt.plot(heures, cellules, marker='o', color='green')

plt.title("Cell Growth Over Time")
plt.xlabel("Time (hours)")
plt.ylabel("Number of Cells")

plt.grid(True)
plt.show()