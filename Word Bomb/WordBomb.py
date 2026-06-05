import time
import random

# --- FUNCIÓN 1: CARGAR EL DICCIONARIO ---
def cargar_diccionario(ruta_archivo):
    print("Cargando diccionario... (esto puede tomar un segundo)")
    palabras = set() 
    
    try:
        with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
            for linea in archivo:
                palabra_limpia = linea.strip().lower()
                if palabra_limpia != "":
                    palabras.add(palabra_limpia)
        return palabras
    except FileNotFoundError:
        print(f"¡Error! No se encontró el archivo '{ruta_archivo}'.")
        return set()

# --- FUNCIÓN 2: GENERAR SÍLABAS DINÁMICAS ---
def obtener_silaba_dinamica(lista_palabras):
    """Extrae un fragmento de 2 o 3 letras de una palabra real del diccionario."""
    while True:
        # Elegimos una palabra completamente al azar
        palabra = random.choice(lista_palabras)
        
        # Solo usamos palabras de 4 letras o más para evitar fragmentos muy cortos
        if len(palabra) >= 4:
            # Decidimos al azar si queremos un reto de 2 o 3 letras
            longitud = random.randint(2, 3) 
            
            # Elegimos un punto de corte aleatorio y extraemos el pedacito
            inicio = random.randint(0, len(palabra) - longitud)
            silaba = palabra[inicio:inicio+longitud]
            
            return silaba

# --- FUNCIÓN 3: LÓGICA PRINCIPAL DEL JUEGO ---
def main():
    palabras_validas = cargar_diccionario("listado-general.txt")
    
    if len(palabras_validas) == 0:
        print("El juego no puede iniciar sin el diccionario. Revisa el archivo.")
        return 

    print(f"¡Diccionario cargado con {len(palabras_validas)} palabras!")
    
    # Convertimos el 'set' en una lista para poder elegir la sílaba al azar
    lista_para_sorteos = list(palabras_validas)
    
    tiempo_maximo = 10.0
    vidas = 3
    rondas_ganadas = 0
    
    print("\n=== ¡Bienvenido a WORD BOMB! ===")
    
    while vidas > 0:
        print("\n" + "="*40)
        print(f"❤️ Vidas restantes: {vidas}  |  🏆 Rondas ganadas: {rondas_ganadas}")
        print("="*40)
        
        # Generamos la sílaba dinámica para esta ronda
        silaba_actual = obtener_silaba_dinamica(lista_para_sorteos)
        
        print(f"⏱️ Tienes {tiempo_maximo} segundos.")
        print(f"💣 La palabra debe contener: '{silaba_actual.upper()}'")
        
        tiempo_inicio = time.time()
        palabra_usuario = input("\nEscribe tu palabra: ").lower().strip()
        tiempo_final = time.time()
        tiempo_transcurrido = tiempo_final - tiempo_inicio
        
        # Validaciones
        if tiempo_transcurrido > tiempo_maximo:
            print("\n¡BOOOOOOM! 💥")
            print(f"Tardaste {tiempo_transcurrido:.2f} segundos. ¡Se acabó el tiempo!")
            vidas -= 1
            
        elif silaba_actual not in palabra_usuario:
            print(f"\n❌ ¡BOOM! La palabra '{palabra_usuario}' no contiene '{silaba_actual.upper()}'.")
            vidas -= 1
            
        elif palabra_usuario not in palabras_validas:
            print(f"\n❌ ¡BOOM! '{palabra_usuario}' no existe en el diccionario.")
            vidas -= 1
            
        else:
            print(f"\n✅ ¡Te salvaste! Respondiste en solo {tiempo_transcurrido:.2f} segundos.")
            rondas_ganadas += 1

    # Fin del juego
    print("\n" + "*"*40)
    print("💀 GAME OVER 💀")
    print(f"Sobreviviste a {rondas_ganadas} rondas. ¡Bien jugado!")
    print("*"*40)

if __name__ == '__main__':
    main()