"""Generates the 5x5 risk matrix for the GlobalSync assessment (Task 1.2)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

L = ["Rare", "Unlikely", "Possible", "Likely", "Almost\nCertain"]
I = ["Insignificant", "Minor", "Moderate", "Major", "Catastrophic"]

def colour(score):
    if score <= 4: return "#9bd18b"
    if score <= 9: return "#f3e27b"
    if score <= 16: return "#f2a65a"
    return "#e06666"

# (label, likelihood 1-5, impact 1-5)
alleg = [("A", 4, 5), ("B", 3, 5), ("C", 5, 4), ("D", 3, 4)]

fig, ax = plt.subplots(figsize=(9, 7))
for l in range(1, 6):
    for i in range(1, 6):
        ax.add_patch(Rectangle((i - 1, l - 1), 1, 1, facecolor=colour(l * i), edgecolor="white", lw=2))
        ax.text(i - 0.93, l - 0.2, str(l * i), fontsize=8, color="#444")

for name, l, i in alleg:
    ax.scatter(i - 0.5, l - 0.5, s=900, color="#1f3b73", zorder=3, edgecolor="white", lw=2)
    ax.text(i - 0.5, l - 0.5, name, color="white", ha="center", va="center",
            fontsize=15, fontweight="bold", zorder=4)

ax.set_xlim(0, 5); ax.set_ylim(0, 5)
ax.set_xticks([x + 0.5 for x in range(5)]); ax.set_xticklabels(I, fontsize=9)
ax.set_yticks([y + 0.5 for y in range(5)]); ax.set_yticklabels(L, fontsize=9)
ax.set_xlabel("IMPACT", fontweight="bold"); ax.set_ylabel("LIKELIHOOD", fontweight="bold")
ax.set_title("GlobalSync Inc. - Inherent Risk Matrix (5x5)\nA: EU-US transfers | B: Brazil bribery | C: DSR failures | D: SOX controls",
             fontsize=11, fontweight="bold")
for s in ax.spines.values(): s.set_visible(False)
ax.tick_params(length=0)
fig.text(0.5, 0.01, "Score = Likelihood x Impact.  Low 1-4 | Medium 5-9 | High 10-16 | Critical 17-25",
         ha="center", fontsize=8)
plt.tight_layout(rect=(0, 0.03, 1, 1))
plt.savefig("evidence/risk_matrix.png", dpi=170)
