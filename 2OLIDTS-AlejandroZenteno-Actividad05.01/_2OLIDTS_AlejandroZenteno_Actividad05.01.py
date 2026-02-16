def main():
    
    print("--- Actividad 05.1: Vector de Aves (IA) ---")
    aves = ["Loro gris", "Paloma de diamante", "Loro verde"]
    
    print("-> Valores iniciales de la lista:")
    for ave in aves:
        print(f"   - {ave}")

    
    print("\n[Agregando nuevas aves con append...]")
    aves.append("Guacamayas")
    aves.append("Periquitos Australianos")
    aves.append("Cacatua")

   
    print("\n-> Lista final actualizada:")
    for i, ave in enumerate(aves):
        print(f"   Posicion {i}: {ave}")

if __name__ == "__main__":
    main()