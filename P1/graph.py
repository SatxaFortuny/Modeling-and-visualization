import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# 1. Llegeixo el csv
# -----------------------------
df = pd.read_csv("P1/graph.csv")  

# -----------------------------
# 2. Preparar dades per heatmap
# -----------------------------
meses = ["01","02","03","04","05","06","07","08","09","10","11","12"]
df['Mes'] = df['Mes'].apply(lambda x: str(x).zfill(2))  # convertir 1->'01', 2->'02', etc
df['Mes'] = pd.Categorical(df['Mes'], categories=meses, ordered=True)

# -----------------------------
# 3. Definir taula per heatmap
# -----------------------------
heatmap_data = df.pivot(index="Comunidades y Ciudades Autonomas", 
                        columns="Mes", 
                        values="Variacion")

# -----------------------------
# 4. Crear heatmap
# -----------------------------
plt.figure(figsize=(12,8))
sns.heatmap(heatmap_data, annot=True, fmt=".1f", cmap="coolwarm", center=0)
plt.title("Tasa de variación del IPC por comunidades autónomas - 2024", fontsize=14, fontweight="bold")
plt.xlabel("Mes")
plt.ylabel("Comunidad Autónoma")
plt.tight_layout()
plt.show()
