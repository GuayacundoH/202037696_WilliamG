"""Módulo integrado de lógica de control y posicionamiento."""

import time
from diccionarios_planta import CONFIGURACION_SISTEMAS


def simular_bombeo_hidroelectrico(ciclos_maximos=8):
    """Simula el control de nivel del tanque con corte seguro de ciclos."""
    cfg = CONFIGURACION_SISTEMAS["bombeo_hidroelectrico"]
    nivel = cfg["nivel_inicial"]
    monitoreo = True
    iteracion = 0

    while monitoreo and iteracion < ciclos_maximos:
        iteracion += 1
        print(f"Ciclo {iteracion} | Nivel actual: {nivel}%")
        if nivel == 0 or nivel == 100:
            print("ERROR: Falla de lectura del sensor")
            monitoreo = False
        elif nivel < cfg["umbral_bajo"]:
            print("Control: Bomba encendida - Nivel bajo")
            nivel += cfg["incremento_bomba_on"]
        elif nivel <= cfg["umbral_alto"]:
            print("Control: Operación hidráulica normal")
            nivel += cfg["incremento_normal"]
        else:
            print("Control: Bomba apagada - Tanque lleno")
            nivel -= cfg["decremento_bomba_off"]


def procesar_coordenadas_servo(lecturas):
    """Convierte ángulos a enteros y valida el rango seguro (0° a 180°)."""
    cfg = CONFIGURACION_SISTEMAS["servomotor_brazo"]
    angulos_enteros = [int(angulo) for angulo in lecturas]

    for angulo in angulos_enteros:
        if angulo < cfg["rango_min_grados"] or angulo > cfg["rango_max_grados"]:
            print(f"[ALERTA FÍSICA]: Ángulo fuera de rango ({angulo}°)")
            return angulos_enteros

    print("[ESTADO FÍSICO OK]: Todos los ángulos dentro del rango (0° - 180°).")
    return angulos_enteros


if __name__ == "__main__":
    inicio = time.perf_counter()
    simular_bombeo_hidroelectrico(ciclos_maximos=6)
    cfg_servo = CONFIGURACION_SISTEMAS["servomotor_brazo"]
    muestras = cfg_servo["muestras_base"] * cfg_servo["factor_repeticion"]
    coordenadas = procesar_coordenadas_servo(muestras)
    duracion = time.perf_counter() - inicio
    print(f"Muestras procesadas: {len(coordenadas)} | Tiempo: {duracion:.6f} s")