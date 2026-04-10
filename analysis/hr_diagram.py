import pandas as pd
import matplotlib.pyplot as plt
import glob
from pathlib import Path

# ===== CONFIG =====
DATA_DIR = Path.home() / "genec_runs"
FILE_PATTERN = "test.g*"

# ===== LOAD FILES =====
files = sorted(glob.glob(str(DATA_DIR / FILE_PATTERN)))

if not files:
    print("❌ No GENEC output files found.")
    exit()

teff_list = []
lum_list = []
time_steps = []

teff_list = []
lum_list = []
time_steps = []

for i, file in enumerate(files):
    try:
        with open(file, 'r') as f:
            for line in f:
                # Look for line containing global values
                if "log Teff" in line or "Teff" in line:
                    continue

                parts = line.split()

                # Look for numeric rows
                if len(parts) > 5:
                    try:
                        teff = float(parts[2])
                        lum = float(parts[3])

                        teff_list.append(teff)
                        lum_list.append(lum)
                        time_steps.append(i)
                        break
                    except:
                        continue

    except Exception as e:
        print(f"⚠️ Skipping {file}: {e}")

# ===== PLOT =====
plt.figure(figsize=(8,6))

# Color evolution by time
scatter = plt.scatter(teff_list, lum_list, c=time_steps)

plt.plot(teff_list, lum_list, alpha=0.5)

plt.gca().invert_xaxis()

plt.xlabel("log(Teff)")
plt.ylabel("log(L)")
plt.title("Stellar Evolution HR Diagram")

cbar = plt.colorbar(scatter)
cbar.set_label("Time Step")

plt.grid()
plt.tight_layout()
plt.show()
plt.savefig("hr_diagram.png", dpi=300)
print("✅ HR diagram saved as hr_diagram.png")
