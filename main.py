from validators.string_validators import empieza_con_vocal

# Método Principal
def main():
    texto = "Hola Mundo!"
    
    if (empieza_con_vocal(texto)):
        print(f'El string "{texto}" empieza con vocal.')
    else:
        print(f'El string "{texto}" NO empieza con vocal')


# Estándar en Python: 
# - Si este archivo se está ejecutando directamente, corré main()
# - Si este archivo está siendo importado desde otro archivo, no lo ejecutes automáticamente
if __name__ == "__main__":
    main()
#TRABAJO PRACTICO IMAGEN ARRAY 
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import tkinter as tk
from tkinter import filedialog

# --- CONFIGURACIÓN DEL SELECTOR (MODO #2) ---
root = tk.Tk()
root.withdraw()
root.attributes('-topmost', True)

ruta_archivo = filedialog.askopenfilename(
    title="Selecciona tu imagen (perro.jpg)",
    filetypes=[("Archivos de imagen", "*.jpg *.jpeg *.png")]
)

if ruta_archivo:
    # 1. ASIGNAR LA IMAGEN A UNA VARIABLE
    mi_imagen = Image.open(ruta_archivo)
    print(type(mi_imagen))
    
    # Mostrar la imagen original (como hace Colab al poner el nombre de la variable)
    mi_imagen.show() 

    # 2. CONOCER EL TAMAÑO
    print(f"Tamaño: {mi_imagen.size}")

    # 3. CONVERTIR LA IMAGEN EN ARRAY (Aquí es donde verás los números que pusiste)
    mi_imagen_como_array = np.asarray(mi_imagen)
    print("\n--- MATRIZ DE LA IMAGEN (ARRAY) ---")
    print(mi_imagen_como_array) # <--- ESTO ES LO QUE ME PEDISTE VER
    
    print("\nShape del array completo:", mi_imagen_como_array.shape)

    # 4. VISUALIZAR EL ARRAY COMO IMAGEN
    plt.figure("Imagen Original")
    plt.imshow(mi_imagen_como_array)
    plt.show()

    # 5. SEPARAR LOS CANALES RGB
    array_imagen_rojo = mi_imagen_como_array[:,:,0]
    array_imagen_verde = mi_imagen_como_array[:,:,1]
    array_imagen_azul = mi_imagen_como_array[:,:,2]

    # Mostrar los números del canal rojo por ejemplo
    print("\n--- ARRAY CANAL ROJO ---")
    print(array_imagen_rojo)
    
    print("Shape Rojo:", array_imagen_rojo.shape)
    print("Shape Verde:", array_imagen_verde.shape)
    print("Shape Azul:", array_imagen_azul.shape)

    # 6. VISUALIZAR CANALES EN GRIS (Tal cual el trabajo del profe)
    
    # Canal Rojo
    plt.figure("Canal Rojo - Gris")
    plt.imshow(array_imagen_rojo, cmap='gray')
    plt.show()

    # Canal Verde
    plt.figure("Canal Verde - Gris")
    plt.imshow(array_imagen_verde, cmap='gray')
    plt.show()

    # Canal Azul
    plt.figure("Canal Azul - Gris")
    plt.imshow(array_imagen_azul, cmap='gray')
    plt.show()

else:
    print("No seleccionaste ningún archivo.")