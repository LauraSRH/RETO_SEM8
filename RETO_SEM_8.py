#Reto semana 8 colores en dos idiomas.
diccionario_colores_ingles = {
    "rojo": "red", "naranja": "orange", "amarillo": "yellow",
    "verde": "green", "azul": "blue", "violeta": "purple", "añil": "indigo"
}
diccionario_colores_frances = {
    "verde": "vert", "azul": "bleu", "violeta": "violet", "rojo": "rouge",
    "naranja": "orange", "amarillo": "jaune", "añil": "indigo"
}

print("Bienvenido! Puedes traducir colores del arcoíris a: ingles o frances.")

# Elección de idioma con validación
while True:
    idioma = input("Selecciona 'ingles' o 'frances': ").lower().strip()
    if idioma in ["ingles", "frances"]:
        break
    print("Opción inválida. Intenta de nuevo.")

# Mensajes según idioma
if idioma == "ingles":
    prompt = "Select a color from the rainbow (ej: el cielo es azul): "
    dict_colores = diccionario_colores_ingles
else:
    prompt = "Choisis une couleur de l'arc-en-ciel (ej: el cielo es bleu): "
    dict_colores = diccionario_colores_frances

# Bucle principal para oraciones
while True:
    oracion = input(prompt).lower()
    color_encontrado = None
    for color_es in dict_colores:
        if color_es in oracion:
            color_encontrado = color_es
            break
    
    if color_encontrado:
        traduccion = dict_colores[color_encontrado]
        print(f"'{color_encontrado}' se dice '{traduccion}' en {idioma}.")
    else:
        print("No se encontró un color del arcoíris en tu oración.")
    
    if input("¿Continuar? (s/n): ").lower() != 's':
        break



        





