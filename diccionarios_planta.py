"""Diccionarios de configuración para sistemas de control industrial."""

CONFIGURACION_SISTEMAS = {
    "bombeo_hidroelectrico": {
        "sensor": "Microsonic_Ultrasonico",
        "nivel_inicial": 10,
        "umbral_bajo": 15,
        "umbral_alto": 85,
        "incremento_bomba_on": 5,
        "incremento_normal": 2,
        "decremento_bomba_off": 4,
    },
    "servomotor_brazo": {
        "rango_min_grados": 0,
        "rango_max_grados": 180,
        "muestras_base": [45.5, 90.2, 12.3, 179.9],
        "factor_repeticion": 4000,
    },
}