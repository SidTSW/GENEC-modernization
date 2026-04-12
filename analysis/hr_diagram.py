import matplotlib.pyplot as plt
import glob
from pathlib import Path

# ===== STYLE =====
plt.style.use('dark_background')

# ===== CONFIG =====
DATA_DIR = Path.home() / "genec_runs"
files = sorted(glob.glob(str(DATA_DIR / "test.g*")))

teff_list = []
lum_list = []
time_steps = []

# ===== PARSE FILES =====
for i, file in enumerate(files):
    try:
        with open(file, 'r') as f:
            for line in f:
                parts = line.split()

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
        print(f"Skipping {file}: {e}")

# ===== PLOT =====
plt.figure(figsize=(10,7))

# Color by temperature (better visual)
scatter = plt.scatter(
    teff_list,
    lum_list,
    c=teff_list,
    cmap='plasma',
    s=25
)

# Evolution track
plt.plot(teff_list, lum_list, color='white', alpha=0.6, linewidth=1.5)

# HR diagram convention
plt.gca().invert_xaxis()

plt.xlabel("log(Teff)")
plt.ylabel("log(L)")
plt.title("Stellar Evolution HR Diagram")

cbar = plt.colorbar(scatter)
cbar.set_label("Temperature")

plt.grid(alpha=0.2)
plt.tight_layout()

# Save instead of show (WSL safe)
plt.savefig("hr_diagram.png", dpi=300)

print("✅ HR diagram saved as hr_diagram.png")
