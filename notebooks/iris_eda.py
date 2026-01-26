# jupytext-friendly script (versionierbar)
# %% [markdown]
# Iris EDA (jupytext-friendly script)
# Kurzes Beispiel: Laden des Iris-Datasets, grundlegende EDA, einfache Visualisierungen.

# %%
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn import datasets
from src.data_processing import normalize_column

sns.set(style="whitegrid")

# %%
iris = datasets.load_iris(as_frame=True)
df = iris.frame.copy()
df["target_name"] = df["target"].map(dict(enumerate(iris.target_names)))

# %% [markdown]
# Schnelle Übersicht

# %%
print(df.shape)
display(df.head())

# %% [markdown]
# Gruppen-Statistiken

# %%
grouped = df.groupby("target_name").mean()
print(grouped)

# %% [markdown]
# Paarplot (nur numerische Features)

# %%
sns.pairplot(df, hue="target_name", corner=True)
plt.suptitle("Pairplot Iris", y=1.02)
plt.show()

# %% [markdown]
# Normalisieren einer Spalte als Beispiel

# %%
df2 = df.copy()
df2 = normalize_column(df2, "sepal length (cm)")
display(df2.head())

# %% [markdown]
# Speichere Beispiel-Plot

# %%
fig, ax = plt.subplots()
sns.boxplot(x="target_name", y="sepal length (cm)", data=df, ax=ax)
ax.set_title("Sepal length per species")
fig.tight_layout()
fig.savefig("notebooks/fig_sepal_length_by_species.png")
print("Saved figure: notebooks/fig_sepal_length_by_species.png")

