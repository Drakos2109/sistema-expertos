
def si_no(pregunta: str) -> bool:
    while True:
        r = input(f"{pregunta} (s/n): ").strip().lower()
        if r in ("s", "si", "sí"):
            return True
        if r in ("n", "no"):
            return False
        print("Responde 's' (sí) o 'n' (no).")

def diagnosticar(
    no_arranca: bool,
    luces_tablero_apagadas: bool,
    luces_tablero_encendidas: bool,
    se_apaga_al_acelerar: bool,
    humo_negro: bool,
    humo_blanco_constante: bool,
) -> str:
   
    if humo_negro:
        return "Posible causa: mezcla rica de combustible."
    if humo_blanco_constante:
        return "Posible causa: falla en la junta de culata."

    
    if no_arranca and luces_tablero_apagadas:
        return "Posible causa: batería descargada."
    if no_arranca and luces_tablero_encendidas:
        return "Posible causa: fallo en el motor de arranque."


    if se_apaga_al_acelerar:
        return "Posible causa: problema en el suministro de combustible."

    return "Sin coincidencias claras con las reglas iniciales."

if __name__ == "__main__":
    print("=" * 68)
    print(" MINI SISTEMA EXPERTO: DIAGNÓSTICO (REGLAS INICIALES) ")
    print("=" * 68)

    no_arranca = si_no("¿El auto NO arranca?")
   
    if no_arranca:
        luces_tablero_encendidas = si_no("¿Las luces del tablero están encendidas?")
        luces_tablero_apagadas = not luces_tablero_encendidas
    else:
        
        luces_tablero_encendidas = False
        luces_tablero_apagadas = False

    se_apaga_al_acelerar = si_no("¿El auto se apaga al acelerar?")
    humo_negro = si_no("¿Sale humo NEGRO por el escape?")
    humo_blanco_constante = si_no("¿Sale humo BLANCO de forma constante por el escape?")

    resultado = diagnosticar(
        no_arranca,
        luces_tablero_apagadas,
        luces_tablero_encendidas,
        se_apaga_al_acelerar,
        humo_negro,
        humo_blanco_constante,
    )
    print("\n" + resultado)
    print("Nota: herramienta de apoyo; no reemplaza un diagnóstico profesional.")
