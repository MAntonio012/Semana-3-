# promedio_clima_funcional.py
# Solución basada en programación estructurada con énfasis en funciones puras y separación de E/S.

def leer_temperatura(dia: str) -> float:
    """Lee y valida una temperatura para un día dado."""
    while True:
        try:
            valor = input(f"[{dia}] °C: ").strip()
            return float(valor)
        except ValueError:
            print(" ❌ Entrada no válida. Use un número (ej: 23.5).")

def recolectar_datos_semana() -> list:
    """Retorna una lista de 7 temperaturas (una por día de la semana)."""
    dias = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]
    return [leer_temperatura(d) for d in dias]

def promedio_aritmetico(valores: list) -> float:
    """Calcula el promedio de una lista numérica. Retorna 0.0 si está vacía."""
    return sum(valores) / len(valores) if valores else 0.0

def mostrar_reporte(prom: float) -> None:
    """Presenta el resultado final con formato estandarizado."""
    print("\n📊 Reporte Climático Semanal")
    print("──────────────────────────────")
    print(f"Promedio: {prom:.2f} °C")

# Flujo principal
if __name__ == "__main__":
    print("🌤️  Sistema de Análisis Climático — Modo Tradicional")
    datos = recolectar_datos_semana()
    resultado = promedio_aritmetico(datos)
    mostrar_reporte(resultado)