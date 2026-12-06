from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Change to ~/Desktop/seawallProbes/0 if it went to Desktop instead of Downloads
probe_dir = Path(r"C:\Users\USER\Downloads\seawallProbes\0")
out_dir = Path(r"C:\Users\USER\Downloads\seawallProbes")
fields = ["p", "p_rgh", "alpha.water"]


def parse_probe_file(filepath):
  coords = {}
  rows = []
  with open(filepath, "r") as f:
    for line in f:
      line = line.strip()
      if not line:
        continue
      if line.startswith("# Probe"):
        # Format: # Probe 0 (3 0.05 0.05)
        parts = line.split("(", 1)
        idx = int(parts[0].split()[2])
        xyz = tuple(float(v) for v in parts[1].rstrip(")").split())
        coords[idx] = xyz
      elif line.startswith("#"):
        continue
      else:
        vals = [float(v) for v in line.split()]
        rows.append(vals)
  n_probes = len(coords)
  cols = ["time"] + [f"probe_{i}" for i in range(n_probes)]
  df = pd.DataFrame(rows, columns=cols)
  return df, coords


dfs = {}
coords = None
for fld in fields:
  df_f, c = parse_probe_file(probe_dir / fld)
  coords = c
  dfs[fld] = df_f

long_frames = []
for i, (x, y, z) in sorted(coords.items()):
  sub = pd.DataFrame({
      "time": dfs["p"]["time"],
      "probe_id": i,
      "x": x,
      "y": y,
      "z": z,
      "p": dfs["p"][f"probe_{i}"],
      "p_rgh": dfs["p_rgh"][f"probe_{i}"],
      "alpha_water": dfs["alpha.water"][f"probe_{i}"],
  })
  long_frames.append(sub)

tidy_df = pd.concat(long_frames, ignore_index=True).sort_values(
    ["probe_id", "time"]
)
out_csv = out_dir / "seawall_probes_timeseries.csv"
tidy_df.to_csv(out_csv, index=False)

print("Saved CSV to:", out_csv, "with shape:", tidy_df.shape)
print("Time range:", tidy_df["time"].min(), "to", tidy_df["time"].max())
print("\nPeak and min p (Pa) per probe:")
summary = tidy_df.groupby(["probe_id", "x", "z"])["p"].agg(
    ["min", "max", "mean"]
)
print(summary.to_string())

fig, ax = plt.subplots(figsize=(9, 5))
for i, (x, y, z) in sorted(coords.items())[:6]:
  sub = tidy_df[tidy_df["probe_id"] == i]
  ax.plot(sub["time"], sub["p"], label=f"P{i} ({x}, {z})")

ax.set_xlabel("Time (s)")
ax.set_ylabel("Pressure p (Pa)")
ax.set_title("Wave–Seawall Pressure Time Series (Bed & Toe Probes)")
ax.legend(loc="best", fontsize=8)
ax.grid(True, alpha=0.3)
plt.tight_layout()

out_png = out_dir / "seawall_toe_pressures.png"
plt.savefig(out_png, dpi=200)
plt.show()
print("\nSaved plot to:", out_png)