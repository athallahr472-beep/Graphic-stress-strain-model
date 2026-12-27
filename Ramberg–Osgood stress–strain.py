import numpy as np
import matplotlib.pyplot as plt

print("Starting...")

E = 200000      # MPa
fy = 350        # MPa
alpha = 0.002
n = 5

stress = np.linspace(0, 500, 500)
strain = stress / E + alpha * (stress / fy) ** n

plt.figure(figsize=(8, 5))
plt.plot(strain, stress, linewidth=2)

plt.xlabel("Strain")
plt.ylabel("Stress (MPa)")
plt.title("Ramberg-Osgood Stress-Strain Curve")
plt.grid(True)

plt.tight_layout()

plt.savefig("ramberg_osgood.png", dpi=300)

print("Figure saved as ramberg_osgood.png")

plt.show()

print("Finished")