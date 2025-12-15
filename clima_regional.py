# clima_regional.py
# Solución orientada a objetos con abstracción por región climática.

from abc import ABC, abstractmethod

class RegistroClima(ABC):
    """
    Clase abstracta base para registros de temperatura semanal.
    Define la interfaz común: recolección y cálculo de promedio.
    """
    def __init__(self, nombre_region: str = "Desconocida"):
        self._region = nombre_region
        self._datos = []  # protegido: acceso permitido en subclases

    @abstractmethod
    def etiquetas_dias(self) -> list:
        """Retorna las etiquetas usadas para los días (personalizable por región)."""
        pass

    def capturar_semana(self) -> None:
        """Interfaz estandarizada para entrada de datos."""
        print(f"\n📍 Región: {self._region}")
        for dia in self.etiquetas_dias():
            while True:
                try:
                    t = float(input(f"  {dia}: "))
                    self._datos.append(t)
                    break
                except ValueError:
                    print("    ⚠️  Valor inválido. Intente nuevamente.")

    def promedio(self) -> float:
        """Cálculo del promedio (implementación común)."""
        return sum(self._datos) / len(self._datos) if self._datos else 0.0

    def resumen(self) -> str:
        """Método común para presentar resultados."""
        return f"Región '{self._region}': promedio = {self.promedio():.2f} °C"


class ClimaTropical(RegistroClima):
    """Implementación para zonas tropicales."""
    def etiquetas_dias(self) -> list:
        return ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"]


class ClimaTemplado(RegistroClima):
    """Implementación para zonas templadas (uso de nombres completos en inglés)."""
    def etiquetas_dias(self) -> list:
        return ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"]

    def resumen(self) -> str:
        """Sobrescritura (polimorfismo): formato ampliado para zonas templadas."""
        base = super().resumen()
        rango = max(self._datos) - min(self._datos) if self._datos else 0
        return f"{base} | Variabilidad: {rango:.1f} °C"


# Ejecución
if __name__ == "__main__":
    print("🌍 Sistema de Análisis Climático — Modo POO")
    print("Seleccionar región:")
    print("1) Tropical")
    print("2) Templada")

    opcion = input("→ Opción (1/2): ").strip()
    
    if opcion == "1":
        sistema = ClimaTropical("Amazonía")
    elif opcion == "2":
        sistema = ClimaTemplado("Andes Central")
    else:
        sistema = ClimaTropical("Predeterminada")

    sistema.capturar_semana()
    print("\n✅ Resultado:")
    print(sistema.resumen())