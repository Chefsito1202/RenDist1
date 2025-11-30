# 📦 Instrucciones de Instalación - Sistema de Gestión de Pedidos

## 🎯 ENTREGA 1: Base Modular (ACTUAL)

Esta es la primera entrega con la funcionalidad actual migrada a arquitectura modular.

---

## 📁 Paso 1: Crear la Estructura de Carpetas

Crea la siguiente estructura de carpetas en tu computadora:

```
pedidos_system/
├── config/
├── models/
├── parsers/
├── utils/
├── ui/
│   ├── tabs/
│   ├── dialogs/
│   └── styles/
├── main.py
├── requirements.txt
├── setup_project.py
└── README.md
```

---

## 📝 Paso 2: Copiar los Archivos

Copia cada archivo a su carpeta correspondiente:

### Archivos de Configuración (carpeta `config/`)
- `settings.py`

### Modelos (carpeta `models/`)
- `stock_manager.py`
- `project_manager.py`

### Parsers (carpeta `parsers/`)
- `message_parser.py`

### Utilidades (carpeta `utils/`)
- `excel_utils.py`
- `fuzzy_matching.py`

### Interfaz - Tabs (carpeta `ui/tabs/`)
- `registro_tab.py`
- `stock_tab.py`

### Interfaz - Diálogos (carpeta `ui/dialogs/`)
- `new_message_dialog.py`

### Interfaz - Estilos (carpeta `ui/styles/`)
- `qss_styles.py`

### Interfaz - Principal (carpeta `ui/`)
- `main_window.py`

### Raíz del proyecto
- `main.py`
- `requirements.txt`
- `setup_project.py`
- `README.md`

---

## 🔧 Paso 3: Crear Archivos __init__.py

Ejecuta el script de configuración:

```bash
python setup_project.py
```

Esto creará automáticamente todos los archivos `__init__.py` necesarios.

---

## 📦 Paso 4: Instalar Dependencias

```bash
pip install -r requirements.txt
```

Esto instalará:
- pandas (manejo de Excel)
- openpyxl (lectura/escritura de Excel)
- PyQt5 (interfaz gráfica)

---

## ▶️ Paso 5: Ejecutar la Aplicación

```bash
python main.py
```

La aplicación se iniciará y creará automáticamente:
- Carpeta `projects/`
- Archivos maestros (STOCK_MAESTRO.xlsx, etc.)
- Subcarpetas (salidas/, entradas/, backups_stock/)

---

## ✅ Verificación

Al ejecutar, deberías ver:

1. **Ventana principal** con 3 pestañas:
   - Registro de Salidas
   - Registro de Entradas
   - Gestión de Stock

2. **Carpeta projects/** con los archivos:
   - STOCK_MAESTRO.xlsx
   - PRODUCTOS_ALIASES.xlsx
   - PRODUCTOS_UNIDADES.xlsx
   - FORMAS_DE_PAGO.xlsx (nuevo)

3. **Consola** mostrando:
   ```
   StockManager: DataFrames recargados
   ```

---

## 🧪 Prueba Rápida

1. Ve a "Registro de Salidas"
2. Haz clic en "Nuevo proyecto" → Ingresa "TEST_2025"
3. Haz clic en "Insertar mensaje nuevo"
4. Pega este mensaje de prueba:

```
Vendedor: Juan
Fecha: 01/03/2025
Cliente: TEST
RUC: 12345678
Direccion: Lima
Forma de Pago: Contado

Producto: 10 cajas test
Precio Unitario: 100
```

5. Haz clic en "Previsualizar"
   - Si sale advertencia sobre producto no reconocido, es normal (aún no has configurado productos)

---

## 📊 Configuración Inicial (Opcional)

Para usar el sistema completamente, necesitas configurar los archivos maestros:

### 1. Abre `projects/STOCK_MAESTRO.xlsx` y agrega:

| ID_PRODUCTO | PRODUCTO_MAESTRO | UNIDAD_BASE | CANTIDAD_INICIAL | ENTRADAS | SALIDAS | STOCK_ACTUAL |
|-------------|------------------|-------------|------------------|----------|---------|--------------|
| P001        | BROCHETAS BAMBU  | MILLAR      | 100              | 0        | 0       | 100          |

### 2. Abre `projects/PRODUCTOS_ALIASES.xlsx` y agrega:

| ALIAS                 | ID_PRODUCTO |
|-----------------------|-------------|
| brochetas bambu       | P001        |
| brocheta bambú        | P001        |

### 3. Abre `projects/PRODUCTOS_UNIDADES.xlsx` y agrega:

| ID_PRODUCTO | UNIDAD_MENSAJE | FACTOR_A_BASE |
|-------------|----------------|---------------|
| P001        | MILLAR         | 1             |
| P001        | CIENTO         | 0.1           |

### 4. Abre `projects/FORMAS_DE_PAGO.xlsx` y agrega:

| FORMA_PAGO      |
|-----------------|
| Contado         |
| Credito 15 Dias |
| Credito 30 Dias |

---

## 🎉 ¡Listo!

Ahora tienes el sistema funcionando con arquitectura modular.

**Próxima Entrega (ENTREGA 2):**
- Sistema de Ventas/Compras (resúmenes)
- Sistema de Cobranza
- Arrastre de deudas entre proyectos
- Cierre de proyectos

---

## 🐛 Solución de Problemas

### Error: "No module named 'config'"
- Verifica que ejecutas desde la carpeta raíz (`pedidos_system/`)
- Verifica que existen todos los `__init__.py`

### Error: "ModuleNotFoundError: No module named 'PyQt5'"
- Ejecuta: `pip install PyQt5`

### La ventana no se abre
- Verifica que tienes Python 3.8 o superior
- En Linux, puede necesitar: `sudo apt-get install python3-pyqt5`

### Los archivos Excel no se crean
- Verifica permisos de escritura en la carpeta
- Ejecuta como administrador (Windows) o con sudo (Linux)

---

## 📞 Soporte

Si encuentras algún problema:
1. Revisa que todos los archivos están en sus carpetas correctas
2. Verifica que se ejecutó `setup_project.py`
3. Revisa la consola para mensajes de error específicos

---

## 📈 Progreso

- ✅ **ENTREGA 1**: Base modular (COMPLETADO)
- ⏳ **ENTREGA 2**: Ventas, Compras, Cobranza (PRÓXIMO)

---

¡Disfruta tu sistema de gestión profesional! 🚀