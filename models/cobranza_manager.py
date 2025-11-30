"""
Gestor de Cobranza - Maneja deudas, abonos y seguimiento de pagos.
Incluye arrastre de deudas entre proyectos.
"""

import os
import pandas as pd
from datetime import datetime

from config.settings import projects_dir_for
from utils.excel_utils import read_excel_safe, write_excel_safe


# Headers para cobranza
COBRANZA_HEADERS = [
    "VENDEDOR",
    "FECHA",
    "CLIENTE",
    "RUC",
    "DIRECCIÓN",
    "IMPORTE",
    "FORMA DE PAGO",
    "DEBE",
    "ABONO",
    "FECHA PAGO",
    "DEUDA RESTANTE",
    "PAGADO",
    "ORIGEN"  # Proyecto de origen (ej. 'MARZO_2025')
]

# Headers para deudas pagadas
DEUDAS_PAGADAS_HEADERS = [
    "VENDEDOR",
    "FECHA",
    "CLIENTE",
    "RUC",
    "DIRECCIÓN",
    "IMPORTE",
    "FORMA DE PAGO",
    "DEBE",
    "ABONO",
    "FECHA PAGO COMPLETO",
    "ORIGEN"
]


class CobranzaManager:
    """
    Gestor de cobranzas y seguimiento de deudas.
    """
    
    def __init__(self, project_name):
        """
        Args:
            project_name (str): Nombre del proyecto (ej. 'MARZO_2025')
        """
        self.project_name = project_name
        self.cobranza_file = self._get_cobranza_filepath()
        self.deudas_pagadas_file = self._get_deudas_pagadas_filepath()
        self._ensure_files_exist()
    
    def _get_cobranza_filepath(self):
        """Retorna la ruta del archivo de cobranza."""
        return os.path.join(
            projects_dir_for("salidas"), 
            f"COBRANZA_{self.project_name}.xlsx"
        )
    
    def _get_deudas_pagadas_filepath(self):
        """Retorna la ruta del archivo de deudas pagadas."""
        return os.path.join(
            projects_dir_for("salidas"), 
            f"DEUDAS_PAGADAS_{self.project_name}.xlsx"
        )
    
    def _ensure_files_exist(self):
        """Crea los archivos si no existen."""
        if not os.path.exists(self.cobranza_file):
            df = pd.DataFrame(columns=COBRANZA_HEADERS)
            write_excel_safe(df, self.cobranza_file, columns=COBRANZA_HEADERS)
        
        if not os.path.exists(self.deudas_pagadas_file):
            df = pd.DataFrame(columns=DEUDAS_PAGADAS_HEADERS)
            write_excel_safe(df, self.deudas_pagadas_file, columns=DEUDAS_PAGADAS_HEADERS)
    
    def import_ventas_con_deuda(self, ventas_con_deuda):
        """
        Importa ventas con deuda al sistema de cobranza.
        
        Args:
            ventas_con_deuda (list): Lista de diccionarios con ventas con deuda
            
        Returns:
            bool: True si se importó correctamente
        """
        if not ventas_con_deuda:
            return True
        
        try:
            # Leer cobranza existente
            df_existing = read_excel_safe(self.cobranza_file)
            
            if df_existing.empty:
                df_existing = pd.DataFrame(columns=COBRANZA_HEADERS)
            
            # Preparar nuevas deudas
            nuevas_deudas = []
            
            for venta in ventas_con_deuda:
                deuda = {
                    "VENDEDOR": venta.get("VENDEDOR", ""),
                    "FECHA": venta.get("FECHA", ""),
                    "CLIENTE": venta.get("CLIENTE", ""),
                    "RUC": venta.get("RUC", ""),
                    "DIRECCIÓN": venta.get("DIRECCIÓN", ""),
                    "IMPORTE": venta.get("IMPORTE", 0),
                    "FORMA DE PAGO": venta.get("FORMA DE PAGO", ""),
                    "DEBE": venta.get("DEBE", 0),
                    "ABONO": 0,
                    "FECHA PAGO": "",
                    "DEUDA RESTANTE": venta.get("DEBE", 0),
                    "PAGADO": "",
                    "ORIGEN": self.project_name
                }
                
                nuevas_deudas.append(deuda)
            
            # Crear DF
            df_new = pd.DataFrame(nuevas_deudas, columns=COBRANZA_HEADERS)
            
            # Convertir columnas numéricas
            for col in ["IMPORTE", "DEBE", "ABONO", "DEUDA RESTANTE"]:
                df_new[col] = pd.to_numeric(df_new[col], errors='coerce').fillna(0)
            
            # Concatenar
            df_out = pd.concat([df_existing, df_new], ignore_index=True)
            
            # Guardar
            write_excel_safe(df_out, self.cobranza_file, columns=COBRANZA_HEADERS)
            
            return True
            
        except Exception as e:
            print(f"Error importando deudas: {e}")
            return False
    
    def get_cobranza_df(self):
        """
        Retorna el DataFrame de cobranza.
        
        Returns:
            pandas.DataFrame: DataFrame con las deudas activas
        """
        df = read_excel_safe(self.cobranza_file)
        
        if df.empty:
            return pd.DataFrame(columns=COBRANZA_HEADERS)
        
        return df
    
    def get_deudas_pagadas_df(self):
        """
        Retorna el DataFrame de deudas pagadas.
        
        Returns:
            pandas.DataFrame: DataFrame con las deudas pagadas
        """
        df = read_excel_safe(self.deudas_pagadas_file)
        
        if df.empty:
            return pd.DataFrame(columns=DEUDAS_PAGADAS_HEADERS)
        
        return df
    
    def registrar_abono(self, row_index, abono, fecha_pago):
        """
        Registra un abono para una deuda.
        Actualiza ABONO, FECHA PAGO y DEUDA RESTANTE.
        Si DEUDA RESTANTE = 0, mueve la deuda a DEUDAS_PAGADAS.
        
        Args:
            row_index (int): Índice de la fila en cobranza
            abono (float): Monto del abono
            fecha_pago (str): Fecha del pago
            
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            df = read_excel_safe(self.cobranza_file)
            
            if df.empty or row_index >= len(df):
                return False, "Índice de fila inválido"
            
            # Obtener valores actuales
            debe = pd.to_numeric(df.at[row_index, "DEBE"], errors='coerce') or 0
            abono_anterior = pd.to_numeric(df.at[row_index, "ABONO"], errors='coerce') or 0
            
            # Calcular nuevo abono total
            nuevo_abono_total = abono_anterior + abono
            
            # Validar que no exceda la deuda
            if nuevo_abono_total > debe:
                return False, f"El abono total ({nuevo_abono_total}) excede la deuda ({debe})"
            
            # Calcular deuda restante
            deuda_restante = debe - nuevo_abono_total
            
            # Actualizar valores
            df.at[row_index, "ABONO"] = nuevo_abono_total
            df.at[row_index, "FECHA PAGO"] = fecha_pago
            df.at[row_index, "DEUDA RESTANTE"] = deuda_restante
            
            # Si deuda restante = 0, marcar como pagado y mover
            if deuda_restante <= 0.01:  # Tolerancia de centavos
                df.at[row_index, "PAGADO"] = "✓"
                df.at[row_index, "DEUDA RESTANTE"] = 0
                
                # Mover a deudas pagadas
                deuda_pagada = df.iloc[row_index].to_dict()
                self._mover_a_deudas_pagadas(deuda_pagada)
                
                # Eliminar de cobranza
                df = df.drop(row_index).reset_index(drop=True)
                
                mensaje = f"Abono registrado. ¡Deuda saldada! Movida a 'Deudas Pagadas'."
            else:
                mensaje = f"Abono registrado. Deuda restante: S/ {deuda_restante:.2f}"
            
            # Guardar
            write_excel_safe(df, self.cobranza_file, columns=COBRANZA_HEADERS)
            
            return True, mensaje
            
        except Exception as e:
            return False, f"Error registrando abono: {e}"
    
    def _mover_a_deudas_pagadas(self, deuda_dict):
        """
        Mueve una deuda a la tabla de deudas pagadas.
        
        Args:
            deuda_dict (dict): Diccionario con los datos de la deuda
        """
        try:
            df_pagadas = read_excel_safe(self.deudas_pagadas_file)
            
            if df_pagadas.empty:
                df_pagadas = pd.DataFrame(columns=DEUDAS_PAGADAS_HEADERS)
            
            # Preparar registro
            registro = {
                "VENDEDOR": deuda_dict.get("VENDEDOR", ""),
                "FECHA": deuda_dict.get("FECHA", ""),
                "CLIENTE": deuda_dict.get("CLIENTE", ""),
                "RUC": deuda_dict.get("RUC", ""),
                "DIRECCIÓN": deuda_dict.get("DIRECCIÓN", ""),
                "IMPORTE": deuda_dict.get("IMPORTE", 0),
                "FORMA DE PAGO": deuda_dict.get("FORMA DE PAGO", ""),
                "DEBE": deuda_dict.get("DEBE", 0),
                "ABONO": deuda_dict.get("ABONO", 0),
                "FECHA PAGO COMPLETO": deuda_dict.get("FECHA PAGO", ""),
                "ORIGEN": deuda_dict.get("ORIGEN", self.project_name)
            }
            
            # Agregar
            df_pagadas = pd.concat([df_pagadas, pd.DataFrame([registro])], ignore_index=True)
            
            # Guardar
            write_excel_safe(df_pagadas, self.deudas_pagadas_file, columns=DEUDAS_PAGADAS_HEADERS)
            
        except Exception as e:
            print(f"Error moviendo a deudas pagadas: {e}")
    
    def archivar_deuda_incobrable(self, row_index, motivo="Incobrable"):
        """
        Archiva una deuda como incobrable.
        
        Args:
            row_index (int): Índice de la fila
            motivo (str): Motivo del archivo
            
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            df = read_excel_safe(self.cobranza_file)
            
            if df.empty or row_index >= len(df):
                return False, "Índice inválido"
            
            # Marcar como pagado (con motivo)
            df.at[row_index, "PAGADO"] = f"ARCHIVADO: {motivo}"
            df.at[row_index, "FECHA PAGO"] = datetime.now().strftime("%d/%m/%Y")
            
            # Mover a deudas pagadas
            deuda_dict = df.iloc[row_index].to_dict()
            self._mover_a_deudas_pagadas(deuda_dict)
            
            # Eliminar de cobranza
            df = df.drop(row_index).reset_index(drop=True)
            
            # Guardar
            write_excel_safe(df, self.cobranza_file, columns=COBRANZA_HEADERS)
            
            return True, "Deuda archivada como incobrable"
            
        except Exception as e:
            return False, f"Error archivando deuda: {e}"
    
    def get_deudas_pendientes_para_arrastre(self):
        """
        Retorna las deudas pendientes (PAGADO = '') para arrastrar al siguiente proyecto.
        
        Returns:
            list: Lista de diccionarios con deudas pendientes
        """
        df = self.get_cobranza_df()
        
        if df.empty:
            return []
        
        # Filtrar deudas sin pagar
        df_pendientes = df[df["PAGADO"] == ""]
        
        return df_pendientes.to_dict('records')