"""
Script para forzar la generación de ventas desde un archivo de salidas.
Útil para diagnosticar problemas.
"""

import sys
import os

# Agregar el directorio actual al path para importar módulos
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from models.ventas_manager import VentasManager

def main():
    print()
    print("=" * 60)
    print("FORZAR GENERACIÓN DE VENTAS")
    print("=" * 60)
    print()
    
    # Configuración
    project_name = "MARZO_2025"  # Cambiar según tu proyecto
    salidas_file = f"projects/salidas/{project_name}.xlsx"
    
    print(f"Proyecto: {project_name}")
    print(f"Archivo origen: {salidas_file}")
    print()
    
    # Verificar que existe
    if not os.path.exists(salidas_file):
        print(f"❌ ERROR: El archivo {salidas_file} no existe")
        print()
        print("Archivos disponibles en projects/salidas:")
        if os.path.exists("projects/salidas"):
            for f in os.listdir("projects/salidas"):
                if f.endswith(".xlsx") and not f.startswith(("VENTAS_", "COBRANZA_", "DEUDAS_")):
                    print(f"  - {f}")
        print()
        input("Presiona ENTER para salir...")
        return
    
    print("✓ Archivo de salidas encontrado")
    print()
    
    try:
        # Crear manager
        print("1. Creando VentasManager...")
        ventas_mgr = VentasManager(project_name)
        print(f"   ✓ Archivo destino: {ventas_mgr.ventas_file}")
        print()
        
        # Generar ventas
        print("2. Generando resumen de ventas...")
        ventas = ventas_mgr.generate_ventas_from_salidas(salidas_file)
        print(f"   ✓ Ventas generadas: {len(ventas) if ventas else 0}")
        print()
        
        if not ventas:
            print("⚠️  No se generaron ventas.")
            print("   Posibles causas:")
            print("   - El archivo de salidas está vacío")
            print("   - Faltan columnas requeridas")
            print("   - Los datos no están en el formato esperado")
            print()
            
            # Mostrar contenido del archivo
            import pandas as pd
            df = pd.read_excel(salidas_file)
            print(f"   Filas en archivo: {len(df)}")
            print(f"   Columnas: {list(df.columns)}")
            print()
            
            if not df.empty:
                print("   Primeras 2 filas:")
                print(df.head(2).to_string())
                print()
            
            input("Presiona ENTER para salir...")
            return
        
        # Mostrar ventas generadas
        print("3. Ventas generadas:")
        for i, venta in enumerate(ventas, 1):
            print(f"   Venta {i}:")
            print(f"      Cliente: {venta.get('CLIENTE', 'N/A')}")
            print(f"      Importe: S/ {venta.get('IMPORTE', 0):,.2f}")
            print(f"      Forma de Pago: {venta.get('FORMA DE PAGO', 'N/A')}")
        print()
        
        # Guardar
        print("4. Guardando en Excel...")
        success = ventas_mgr.append_ventas(ventas)
        
        if success:
            print(f"   ✅ ÉXITO: Ventas guardadas en {ventas_mgr.ventas_file}")
            print()
            print("   Ahora ve a la pestaña 'Ventas' en el programa")
            print("   y presiona 'Refrescar' para ver los cambios.")
        else:
            print("   ❌ ERROR: No se pudieron guardar las ventas")
        
    except Exception as e:
        print()
        print(f"❌ ERROR: {e}")
        print()
        import traceback
        traceback.print_exc()
    
    print()
    print("=" * 60)
    input("Presiona ENTER para salir...")

if __name__ == "__main__":
    main()