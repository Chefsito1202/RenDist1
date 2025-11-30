"""
Tab de Ventas - Muestra resúmenes de ventas con campos de pago.
Permite marcar Efectivo, Depósito, Debe (✓, X o montos).
"""

from PyQt5 import QtWidgets, QtCore
import pandas as pd

from models.project_manager import ProjectManager
from models.ventas_manager import VentasManager, VENTAS_HEADERS


class VentasTab(QtWidgets.QWidget):
    """
    Tab para visualización y gestión de ventas.
    """
    
    # Señal para notificar cambios
    ventas_updated = QtCore.pyqtSignal()
    
    def __init__(self):
        super().__init__()
        self.project_manager = ProjectManager()
        self.ventas_manager = None
        self.current_project = None
        
        self._setup_ui()
        self._connect_signals()
        self.refresh_projects()
    
    def _setup_ui(self):
        """Configura la interfaz del tab."""
        main_layout = QtWidgets.QVBoxLayout(self)
        
        # --- Top bar: Selector de proyectos ---
        top_layout = QtWidgets.QHBoxLayout()
        
        self.cb_projects = QtWidgets.QComboBox()
        self.btn_refresh = QtWidgets.QPushButton("Refrescar")
        self.btn_sync_cobranza = QtWidgets.QPushButton("🔄 Sincronizar con Cobranza")
        self.btn_sync_cobranza.setStyleSheet("background: #28a745; color: white;")
        self.btn_open_file = QtWidgets.QPushButton("Abrir Excel")
        
        top_layout.addWidget(QtWidgets.QLabel("Proyecto:"))
        top_layout.addWidget(self.cb_projects)
        top_layout.addWidget(self.btn_refresh)
        top_layout.addWidget(self.btn_sync_cobranza)
        top_layout.addWidget(self.btn_open_file)
        top_layout.addStretch()
        
        main_layout.addLayout(top_layout)
        
        # --- Info ---
        info = QtWidgets.QLabel(
            "Resumen de ventas generado automáticamente desde Salidas.\n"
            "• Edita Efectivo/Depósito/Debe directamente en el Excel\n"
            "• Usa 'Sincronizar con Cobranza' para enviar deudas al sistema de cobranza"
        )
        info.setStyleSheet("font-style: italic; color: #555;")
        main_layout.addWidget(info)
        
        # --- Tabla de ventas ---
        self.table = QtWidgets.QTableWidget()
        self.table.setAlternatingRowColors(True)
        self.table.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        main_layout.addWidget(self.table)
        
        # --- Status bar ---
        self.status = QtWidgets.QStatusBar()
        main_layout.addWidget(self.status)
    
    def _connect_signals(self):
        """Conecta las señales de los botones."""
        self.cb_projects.currentIndexChanged.connect(self.on_project_changed)
        self.btn_refresh.clicked.connect(self.refresh_table)
        self.btn_sync_cobranza.clicked.connect(self.sync_to_cobranza)
        self.btn_open_file.clicked.connect(self.open_ventas_file)
    
    def refresh_projects(self):
        """Recarga la lista de proyectos (solo archivos base, sin resúmenes)."""
        all_files = self.project_manager.list_projects("salidas")
        
        # Filtrar solo proyectos base (excluir VENTAS_, COBRANZA_, DEUDAS_PAGADAS_)
        projects = []
        for f in all_files:
            filename = f.upper()
            # Excluir archivos de resumen
            if not any(filename.startswith(prefix) for prefix in ['VENTAS_', 'COBRANZA_', 'DEUDAS_PAGADAS_']):
                projects.append(f)
        
        self.cb_projects.blockSignals(True)
        self.cb_projects.clear()
        
        if not projects:
            self.cb_projects.addItem("(ninguno)")
        else:
            for p in projects:
                # Quitar extensión .xlsx para mostrar
                project_name = p.replace(".xlsx", "") if p.endswith(".xlsx") else p
                self.cb_projects.addItem(project_name)
        
        self.cb_projects.blockSignals(False)
        
        # Cargar primer proyecto
        if projects:
            self.on_project_changed(0)
    
    def on_project_changed(self, index):
        """Maneja el cambio de proyecto."""
        project = self.cb_projects.currentText()
        
        if not project or project == "(ninguno)":
            self.current_project = None
            self.ventas_manager = None
            self.table.setRowCount(0)
            return
        
        self.current_project = project
        self.ventas_manager = VentasManager(project)
        self.refresh_table()
    
    def refresh_table(self):
        """Recarga la tabla de ventas."""
        if not self.ventas_manager:
            return
        
        df = self.ventas_manager.get_ventas_df()
        
        if df.empty:
            self.table.setRowCount(0)
            self.table.setColumnCount(len(VENTAS_HEADERS))
            self.table.setHorizontalHeaderLabels(VENTAS_HEADERS)
            self.status.showMessage("No hay ventas registradas")
            return
        
        self.table.setRowCount(df.shape[0])
        self.table.setColumnCount(df.shape[1])
        
        header_labels = [str(col) for col in df.columns]
        self.table.setHorizontalHeaderLabels(header_labels)
        
        # Llenar tabla
        for r in range(df.shape[0]):
            for c in range(df.shape[1]):
                val = df.iat[r, c]
                item = QtWidgets.QTableWidgetItem(str(val) if pd.notna(val) else "")
                
                # Alinear IMPORTE a la derecha
                if df.columns[c] == "IMPORTE":
                    item.setTextAlignment(QtCore.Qt.AlignRight | QtCore.Qt.AlignVCenter)
                
                # Colorear columnas de pago
                if df.columns[c] in ("EFECTIVO", "DEPÓSITO", "DEBE"):
                    val_str = str(val).strip().upper()
                    if val_str == "✓" or (val_str and val_str != "NAN"):
                        if df.columns[c] == "DEBE":
                            item.setBackground(QtCore.Qt.yellow)
                        else:
                            item.setBackground(QtCore.Qt.green)
                
                self.table.setItem(r, c, item)
        
        self.table.resizeColumnsToContents()
        self.status.showMessage(f"{len(df)} ventas | Proyecto: {self.current_project}")
    
    def sync_to_cobranza(self):
        """Sincroniza las ventas con deuda al sistema de cobranza."""
        if not self.ventas_manager:
            QtWidgets.QMessageBox.warning(
                self,
                "Atención",
                "Selecciona un proyecto primero."
            )
            return
        
        # Obtener ventas con deuda
        ventas_con_deuda = self.ventas_manager.get_ventas_con_deuda()
        
        if not ventas_con_deuda:
            QtWidgets.QMessageBox.information(
                self,
                "Sin Deudas",
                "No hay ventas con deuda para sincronizar."
            )
            return
        
        # Confirmar
        res = QtWidgets.QMessageBox.question(
            self,
            "Confirmar Sincronización",
            f"Se sincronizarán {len(ventas_con_deuda)} ventas con deuda al sistema de Cobranza.\n\n"
            f"¿Continuar?",
            QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No
        )
        
        if res != QtWidgets.QMessageBox.Yes:
            return
        
        try:
            # Importar al sistema de cobranza
            from models.cobranza_manager import CobranzaManager
            
            cobranza_mgr = CobranzaManager(self.current_project)
            success = cobranza_mgr.import_ventas_con_deuda(ventas_con_deuda)
            
            if success:
                QtWidgets.QMessageBox.information(
                    self,
                    "Sincronización Exitosa",
                    f"{len(ventas_con_deuda)} ventas sincronizadas con Cobranza.\n\n"
                    f"Ve a la pestaña 'Cobranza' para gestionar los pagos."
                )
                self.ventas_updated.emit()
            else:
                QtWidgets.QMessageBox.critical(
                    self,
                    "Error",
                    "No se pudo sincronizar con Cobranza."
                )
        
        except Exception as e:
            QtWidgets.QMessageBox.critical(
                self,
                "Error",
                f"Error en sincronización:\n{e}"
            )
    
    def open_ventas_file(self):
        """Abre el archivo de ventas en Excel."""
        if not self.ventas_manager:
            QtWidgets.QMessageBox.warning(
                self,
                "Atención",
                "Selecciona un proyecto primero."
            )
            return
        
        from utils.excel_utils import open_file_with_default_app
        open_file_with_default_app(self.ventas_manager.ventas_file)