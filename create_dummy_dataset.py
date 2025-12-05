import pandas as pd
import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt

# 1. Define the "Real" Biological Truth
# We allow k1 and n to be passed as arguments now, so we can simulate different "patients"
def true_biology(state, t, k1, n):
    # Fixed parameters for this specific biological system
    k2, k3, k4, k5, k6 = 0.1, 1.0, 0.1, 1.0, 0.1
    
    M, P, Z = state
    dM = (k1 / (1 + Z**n)) - k2 * M
    dP = k3 * M - k4 * P
    dZ = k5 * P - k6 * Z
    return [dM, dP, dZ]

def generate_dataset(filename, k1_target, n_target, label):
    """
    Generates a dataset with specific biological parameters, adds noise, 
    saves to CSV, and returns data for plotting.
    """
    # 2. Generate Time Points
    t = np.linspace(0, 100, 40) # 40 measurements over 100 hours

    # 3. Solve with specific target parameters
    initial_state = [0.1, 0.1, 0.1]
    solution = odeint(true_biology, initial_state, t, args=(k1_target, n_target))
    protein_levels = solution[:, 1]

    # 4. Add "Experimental Noise"
    noise = np.random.normal(0, 0.05, size=len(t))
    noisy_protein = protein_levels + noise

    # 5. Save to CSV
    df = pd.DataFrame({
        'Time': t,
        'Protein_Level': noisy_protein
    })
    df.to_csv(filename, index=False)
    print(f"✅ Generated '{filename}' ({label}).")
    
    return t, noisy_protein

# --- Main Execution ---

print("Generating synthetic datasets...")

# Scenario A: The "Wild Type" (Normal)
# Target: k1=2.5, n=9
t1, p1 = generate_dataset("circadian_data_normal.csv", k1_target=2.5, n_target=9, label="Normal Wild-Type")

# Scenario B: The "Mutant" (Weaker feedback, higher synthesis)
# Target: k1=4.0, n=5
t2, p2 = generate_dataset("circadian_data_mutant.csv", k1_target=4.0, n_target=5, label="Mutant Strain")

# 6. Visual Confirmation
# We plot the data immediately so you can see what the "Experiment" looks like
plt.figure(figsize=(10, 5))
plt.scatter(t1, p1, color='blue', label='Normal Data (k1=2.5, n=9)')
plt.scatter(t2, p2, color='red', label='Mutant Data (k1=4.0, n=5)')
plt.title("Generated Synthetic Biological Data")
plt.xlabel("Time (Hours)")
plt.ylabel("Protein Level (with Noise)")
plt.legend()
plt.grid(True, alpha=0.3)

print("\nPlotting preview... (Close the plot window to finish)")
plt.show()

print("Done! You can now load these files in the main app to test different fitting scenarios.")