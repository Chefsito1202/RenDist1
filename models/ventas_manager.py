"""
Gestor de Ventas - Crea resúmenes de ventas desde salidas detalladas.
Maneja campos de pago: Efectivo, Depósito, Debe.
"""

import os
import pandas as pd
from datetime import datetime

from config.settings import projects_dir_for, HEADERS_SALIDAS
from utils.excel_utils import read_excel_safe, write_excel_safe


# Headers para la tabla de ventas (resumen)
VENTAS_HEADERS = [
    "VENDEDOR",
    "FECHA", 
    "CLIENTE",
    "RUC",
    "DIRECCIÓN",
    "IMPORTE",
    "FORMA DE PAGO",
    "EFECTIVO",
    "DEPÓSITO",
    "DEBE"
]


class VentasManager:
    """
    Gestor de ventas (resúmenes de salidas).
    """
    
    def __init__(self, project_name):
        """
        Args:
            project_name (str): Nombre del proyecto (ej. 'MARZO_2025')
        """
        self.project_name = project_name
        self.ventas_file = self._get_ventas_filepath()
        self._ensure_file_exists()
    
    def _get_ventas_filepath(self):
        """Retorna la ruta del archivo de ventas."""
        return os.path.join(
            projects_dir_for("salidas"), 
            f"VENTAS_{self.project_name}.xlsx"
        )
    
    def _ensure_file_exists(self):
        """Crea el archivo de ventas si no existe."""
        if not os.path.exists(self.ventas_file):
            df = pd.DataFrame(columns=VENTAS_HEADERS)
            write_excel_safe(df, self.ventas_file, columns=VENTAS_HEADERS)
    
    def generate_ventas_from_salidas(self, salidas_file):
        """
        Genera resúmenes de ventas desde el archivo de salidas detalladas.
        Agrupa por (VENDEDOR, FECHA, CLIENTE, RUC, DIRECCIÓN, FORMA DE PAGO).
        
        Args:
            salidas_file (str): Ruta del archivo de salidas detalladas
            
        Returns:
            list: Lista de diccionarios con resúmenes de ventas
        """
        df = read_excel_safe(salidas_file)
        
        if df.empty:
            return []
        
        # Asegurar que tenemos todas las columnas necesarias
        required_cols = ["VENDEDOR", "FECHA", "CLIENTE", "RUC", "DIRECCIÓN", 
                        "FORMA DE PAGO", "PRECIO TOTAL"]
        
        for col in required_cols:
            if col not in df.columns:
                df[col] = ""
        
        # Convertir PRECIO TOTAL a numérico
        df["PRECIO TOTAL"] = pd.to_numeric(df["PRECIO TOTAL"], errors='coerce').fillna(0)
        
        # Agrupar por venta (una venta puede tener múltiples productos)
        group_cols = ["VENDEDOR", "FECHA", "CLIENTE", "RUC", "DIRECCIÓN", "FORMA DE PAGO"]
        
        ventas = []
        
        for group_vals, group_df in df.groupby(group_cols, dropna=False):
            importe = group_df["PRECIO TOTAL"].sum()
            
            venta = {
                "VENDEDOR": group_vals[0] if pd.notna(group_vals[0]) else "",
                "FECHA": group_vals[1] if pd.notna(group_vals[1]) else "",
                "CLIENTE": group_vals[2] if pd.notna(group_vals[2]) else "",
                "RUC": group_vals[3] if pd.notna(group_vals[3]) else "",
                "DIRECCIÓN": group_vals[4] if pd.notna(group_vals[4]) else "",
                "IMPORTE": round(importe, 2),
                "FORMA DE PAGO": group_vals[5] if pd.notna(group_vals[5]) else "",
                "EFECTIVO": "",  # Usuario llena manualmente
                "DEPÓSITO": "",  # Usuario llena manualmente
                "DEBE": ""       # Usuario llena manualmente
            }
            
            ventas.append(venta)
        
        return ventas
    
    def append_ventas(self, ventas):
        """
        Agrega ventas al archivo de ventas.
        
        Args:
            ventas (list): Lista de diccionarios con ventas
            
        Returns:
            bool: True si se agregó correctamente
        """
        if not ventas:
            return True
        
        try:
            # Leer ventas existentes
            df_existing = read_excel_safe(self.ventas_file)
            
            if df_existing.empty:
                df_existing = pd.DataFrame(columns=VENTAS_HEADERS)
            
            # Crear DF con nuevas ventas
            df_new = pd.DataFrame(ventas, columns=VENTAS_HEADERS)
            
            # Convertir columna IMPORTE a numérico
            df_new["IMPORTE"] = pd.to_numeric(df_new["IMPORTE"], errors='coerce').fillna(0)
            
            # Concatenar
            df_out = pd.concat([df_existing, df_new], ignore_index=True)
            
            # Guardar
            write_excel_safe(df_out, self.ventas_file, columns=VENTAS_HEADERS)
            
            return True
            
        except Exception as e:
            print(f"Error agregando ventas: {e}")
            return False
    
    def get_ventas_df(self):
        """
        Retorna el DataFrame de ventas.
        
        Returns:
            pandas.DataFrame: DataFrame con las ventas
        """
        df = read_excel_safe(self.ventas_file)
        
        if df.empty:
            return pd.DataFrame(columns=VENTAS_HEADERS)
        
        return df
    
    def update_pago(self, row_index, efectivo, deposito, debe):
        """
        Actualiza los campos de pago de una venta.
        
        Args:
            row_index (int): Índice de la fila
            efectivo (str): Valor de EFECTIVO (✓ o monto)
            deposito (str): Valor de DEPÓSITO (✓ o monto)
            debe (str): Valor de DEBE (X o monto)
            
        Returns:
            bool: True si se actualizó correctamente
        """
        try:
            df = read_excel_safe(self.ventas_file)
            
            if df.empty or row_index >= len(df):
                return False
            
            df.at[row_index, "EFECTIVO"] = efectivo
            df.at[row_index, "DEPÓSITO"] = deposito
            df.at[row_index, "DEBE"] = debe
            
            write_excel_safe(df, self.ventas_file, columns=VENTAS_HEADERS)
            
            return True
            
        except Exception as e:
            print(f"Error actualizando pago: {e}")
            return False
    
    def get_ventas_con_deuda(self):
        """
        Retorna las ventas que tienen deuda (DEBE != vacío).
        
        Returns:
            list: Lista de diccionarios con ventas con deuda
        """
        df = self.get_ventas_df()
        
        if df.empty:
            return []
        
        # Filtrar ventas con DEBE no vacío
        df_deuda = df[df["DEBE"].notna() & (df["DEBE"] != "")]
        
        ventas_deuda = []
        
        for idx, row in df_deuda.iterrows():
            # Calcular monto de deuda
            debe_val = str(row["DEBE"]).strip().upper()
            
            if debe_val == "X":
                # Si es X, la deuda es el importe completo
                monto_debe = row["IMPORTE"]
            else:
                # Si es un número, usar ese número
                try:
                    monto_debe = float(debe_val)
                except:
                    monto_debe = row["IMPORTE"]
            
            venta = {
                "VENDEDOR": row["VENDEDOR"],
                "FECHA": row["FECHA"],
                "CLIENTE": row["CLIENTE"],
                "RUC": row["RUC"],
                "DIRECCIÓN": row["DIRECCIÓN"],
                "IMPORTE": row["IMPORTE"],
                "FORMA DE PAGO": row["FORMA DE PAGO"],
                "DEBE": monto_debe
            }
            
            ventas_deuda.append(venta)
        
        return ventas_deuda