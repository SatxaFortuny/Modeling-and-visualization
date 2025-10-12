import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Llegir el fitxer CSV
df = pd.read_csv('P1/data.csv', sep=';', decimal=',')

# Crear el gràfic
fig, ax = plt.subplots(figsize=(14, 10))

# Crear arrays per a les dades
x = df['Habitants (pers)'].values
y = df['Emisions (µg/m3)'].values
sizes = df['Superfície total (km2)'].values * 2
noms = df['Nom comarca'].values
superficies = df['Superfície total (km2)'].values

# Dibuixar totes les bombolles
scatter = ax.scatter(x, y, s=sizes, alpha=0.7, c=y, cmap='viridis', 
                    edgecolors='black', linewidth=0.5)

# Afegir etiquetes
for i, nom in enumerate(noms):
    ax.annotate(nom, (x[i], y[i]), xytext=(8, 8), textcoords='offset points',
               fontsize=10, fontweight='bold',
               bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.7))

# Configurar el gràfic
ax.set_xlabel('Habitants (M persones)', fontsize=12, fontweight='bold')
ax.set_ylabel('Emisions (µg/m³)', fontsize=12, fontweight='bold')
ax.set_title('Emissions de les comarques més rellevants a Catalunya', fontsize=16, fontweight='bold', pad=20)
ax.grid(True, alpha=0.3, linestyle='--')

# Afegir barra de colors
cbar = plt.colorbar(scatter, ax=ax)
cbar.set_label('Emisions (µg/m³)', fontsize=11)

# Variable per guardar el text informatiu
info_text = ax.text(0.02, 0.98, 'Fes clic a una bombolla...', 
                   transform=ax.transAxes, fontsize=12,
                   bbox=dict(boxstyle="round,pad=0.5", facecolor="lightblue", alpha=0.8),
                   verticalalignment='top')

# Funció per calcular distàncies
def calcular_distancia(x1, y1, x2, y2):
    return np.sqrt((x2 - x1)**2 + (y2 - y1)**2)

# Funció per als clics
def on_click(event):
    if event.inaxes != ax:
        return
    
    # Coordenades del clic
    x_click, y_click = event.xdata, event.ydata
    
    # Trobar la bombolla més propera
    distancies = []
    for i in range(len(x)):
        dist = calcular_distancia(x_click, y_click, x[i], y[i])
        distancies.append((dist, i))
    
    # Ordenar per distància
    distancies.sort()
    
    # Agafar la més propera
    distancia, index = distancies[0]
    
    # Si està prou a prop, mostrar info
    threshold = 0.1 * max(np.ptp(x), np.ptp(y)) 
    
    if distancia < threshold:
        comarca = noms[index]
        superficie = superficies[index]
        emissions = y[index]
        habitants = x[index]
        
        # Actualitzar text informatiu
        info_text.set_text(f'COMARCA: {comarca}\n'
                          f'SUPERFÍCIE: {superficie} km²\n'
                          f'EMISSIONS: {emissions:.2f} µg/m³\n'
                          f'HABITANTS: {habitants:,}')
        
        # Actualitzar el gràfic
        fig.canvas.draw()

# Connectar el clic a la funció
fig.canvas.mpl_connect('button_press_event', on_click)

plt.tight_layout()
plt.show()