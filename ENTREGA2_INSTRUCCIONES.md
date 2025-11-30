# 📦 ENTREGA 2: Sistema de Ventas, Compras y Cobranza

## 🎉 ¡Nuevas Funcionalidades Implementadas!

### ✅ **Nuevos Módulos:**
1. **VentasManager** - Gestión de resúmenes de ventas
2. **ComprasManager** - Gestión de resúmenes de compras  
3. **CobranzaManager** - Gestión completa de cobranza con abonos

### ✅ **Nuevas Pestañas en la Interfaz:**
1. **💰 Ventas** - Resumen de ventas con campos Efectivo/Depósito/Debe
2. **🛒 Compras** - Resumen simple de compras
3. **💳 Cobranza** - Gestión de deudas con registro de abonos
4. **✅ Deudas Pagadas** - Histórico de deudas saldadas

---

## 📁 **Archivos Nuevos a Agregar:**

### Copiar estos archivos a sus carpetas:

#### **models/**
- `ventas_manager.py` ✅
- `compras_manager.py` ✅
- `cobranza_manager.py` ✅

#### **ui/tabs/**
- `ventas_tab.py` ✅
- `compras_tab.py` ✅
- `cobranza_tab.py` ✅
- `deudas_pagadas_tab.py` ✅

### Archivos a **REEMPLAZAR** (actualizados):
- `ui/tabs/registro_tab.py` ⚠️ REEMPLAZAR
- `ui/main_window.py` ⚠️ REEMPLAZAR

---

## 🚀 **Instalación de la Entrega 2:**

### 1. Copia los archivos nuevos:

```
models/
├── ventas_manager.py        (NUEVO)
├── compras_manager.py       (NUEVO)
└── cobranza_manager.py      (NUEVO)

ui/tabs/
├── registro_tab.py          (REEMPLAZAR)
├── ventas_tab.py            (NUEVO)
├── compras_tab.py           (NUEVO)
├── cobranza_tab.py          (NUEVO)
└── deudas_pagadas_tab.py    (NUEVO)

ui/
└── main_window.py           (REEMPLAZAR)
```

### 2. NO necesitas instalar nuevas dependencias

Ya tienes todo lo necesario de la Entrega 1.

### 3. Ejecuta el programa:

```bash
python main.py
```

---

## 🎯 **Flujo de Trabajo Actualizado:**

### **1. Registrar Salidas (como antes):**
- Ve a **"📤 Salidas"**
- Inserta mensaje nuevo
- Guarda filas

**NUEVO**: Al guardar, automáticamente se genera:
- ✅ Archivo `VENTAS_PROYECTO.xlsx`

---

### **2. Ver Ventas:**
- Ve a **"💰 Ventas"**
- Selecciona el proyecto
- Verás el resumen con columnas:
  - VENDEDOR, FECHA, CLIENTE, RUC, DIRECCIÓN
  - **IMPORTE** (suma total de la venta)
  - **FORMA DE PAGO**
  - **EFECTIVO** (editable en Excel)
  - **DEPÓSITO** (editable en Excel)
  - **DEBE** (editable en Excel)

#### **Marcar Pagos:**
1. Abre el Excel haciendo clic en "Abrir Excel"
2. En las columnas EFECTIVO/DEPÓSITO/DEBE:
   - Marca **✓** si se pagó completo con ese método
   - Marca **X** en DEBE si no se pagó
   - O escribe un **monto** para pagos parciales (ej: `250` en EFECTIVO y `250` en DEBE)

---

### **3. Sincronizar con Cobranza:**
- En la pestaña **"💰 Ventas"**
- Haz clic en **"🔄 Sincronizar con Cobranza"**
- Esto enviará todas las ventas con DEBE al sistema de cobranza

---

### **4. Gestionar Cobranza:**
- Ve a **"💳 Cobranza"**
- Verás todas las deudas pendientes con:
  - DEBE (monto original)
  - ABONO (total abonado)
  - DEUDA RESTANTE (debe - abono)
  - FECHA PAGO (última fecha de pago)
  - ORIGEN (proyecto de origen)

#### **Registrar un Abono:**
1. Selecciona una deuda de la tabla (clic en la fila)
2. Haz clic en **"💰 Registrar Abono"**
3. Ingresa:
   - Monto del abono
   - Fecha de pago
4. Haz clic en "Registrar"

**Si la deuda se salda completamente** (DEUDA RESTANTE = 0):
- Se marca automáticamente con ✓
- Se mueve a **"✅ Deudas Pagadas"**

#### **Archivar Deuda Incobrable:**
1. Selecciona una deuda
2. Haz clic en **"📦 Archivar Incobrable"**
3. La deuda se archiva como "ARCHIVADO: Incobrable"

---

### **5. Ver Histórico de Deudas Pagadas:**
- Ve a **"✅ Deudas Pagadas"**
- Verás todas las deudas:
  - Pagadas completamente
  - Archivadas como incobrables

---

### **6. Compras (Entradas):**
- Al registrar entradas, automáticamente se genera `COMPRAS_PROYECTO.xlsx`
- Ve a **"🛒 Compras"** para ver el resumen:
  - FECHA, PROVEEDOR, IMPORTE

---

## 🗂️ **Estructura de Archivos Generados:**

```
projects/
├── salidas/
│   ├── MARZO_2025.xlsx                  (salidas detalladas)
│   ├── VENTAS_MARZO_2025.xlsx          (resumen de ventas) ✨ NUEVO
│   ├── COBRANZA_MARZO_2025.xlsx        (deudas activas) ✨ NUEVO
│   └── DEUDAS_PAGADAS_MARZO_2025.xlsx  (histórico) ✨ NUEVO
│
└── entradas/
    ├── MARZO_2025.xlsx                  (entradas detalladas)
    └── COMPRAS_MARZO_2025.xlsx         (resumen de compras) ✨ NUEVO
```

---
.
## 📊 **Ejemplo Completo:**

### **Paso 1: Registrar una Venta**
```
Mensaje en Salidas:
Vendedor: David
Fecha: 28/11/2025
Cliente: ACME Corp
RUC: 12345678
Direccion: Lima
Forma de Pago: Credito 15 Dias

Producto: 10 cajas brocheta 4
Precio Unitario: 100

Producto: 5 millares servilletas
Precio Unitario: 50
```

**Resultado:** Se crea venta en `VENTAS_MARZO_2025.xlsx`:
```
IMPORTE: 1250 (10x100 + 5x50)
EFECTIVO: (vacío)
DEPÓSITO: (vacío)
DEBE: (vacío)
```

---

### **Paso 2: Marcar Pagos**
Abres el Excel y marcas:
```
EFECTIVO: 500
DEBE: 750
```

---

### **Paso 3: Sincronizar con Cobranza**
Haces clic en "Sincronizar con Cobranza"

**Resultado:** Se crea registro en `COBRANZA_MARZO_2025.xlsx`:
```
DEBE: 750
ABONO: 0
DEUDA RESTANTE: 750
```

---

### **Paso 4: Cliente Abona 300**
Vas a Cobranza, seleccionas la deuda, "Registrar Abono":
```
Monto: 300
Fecha: 30/11/2025
```

**Resultado:**
```
DEBE: 750
ABONO: 300
DEUDA RESTANTE: 450
```

---

### **Paso 5: Cliente Paga el Resto**
Registras otro abono:
```
Monto: 450
Fecha: 15/12/2025
```

**Resultado:** La deuda se marca como ✓ PAGADO y se mueve a `DEUDAS_PAGADAS_MARZO_2025.xlsx`

---

## 🎨 **Interfaz Mejorada:**

Ahora tienes **7 pestañas**:
1. 📤 Salidas (Registro detallado)
2. 📥 Entradas (Registro detallado)
3. 💰 Ventas (Resumen + Control de pagos)
4. 🛒 Compras (Resumen)
5. 💳 Cobranza (Gestión de deudas)
6. ✅ Deudas Pagadas (Histórico)
7. 📊 Stock (Inventario)

---

## 🔔 **Características Destacadas:**

### ✅ **Generación Automática:**
- Las ventas/compras se generan automáticamente al guardar salidas/entradas
- No necesitas crear archivos manualmente

### ✅ **Sincronización Inteligente:**
- Solo se sincronizan ventas con DEBE != vacío
- Evita duplicados

### ✅ **Gestión de Abonos:**
- Registro de pagos parciales
- Cálculo automático de DEUDA RESTANTE
- Movimiento automático a Deudas Pagadas cuando se salda

### ✅ **Arrastre de Deudas:**
- Las deudas pendientes se pueden arrastrar al siguiente proyecto (próxima actualización)

### ✅ **Histórico Completo:**
- Todas las deudas pagadas se guardan para auditoría
- Las deudas archivadas también quedan registradas

---

## 🐛 **Solución de Problemas:**

### Error: "cannot import VentasManager"
```bash
# Verifica que copiaste los archivos nuevos:
python verify_installation.py
```

### Las ventas no se generan automáticamente
- Verifica que el archivo de salidas tenga datos
- Cierra y abre el programa
- Presiona "Refrescar" en la pestaña Ventas

### No aparecen deudas en Cobranza
- Primero debes marcar DEBE en el Excel de Ventas
- Luego hacer clic en "Sincronizar con Cobranza"

---

## 📈 **Próximas Mejoras (Futuras):**

- 🔄 Sistema de Cierre de Proyecto con arrastre automático de deudas
- 📊 Reportes y gráficos
- 📧 Notificaciones de deudas vencidas
- 💾 Exportación a PDF

---

## 🎉 ¡Disfruta tu Sistema Completo!

Ahora tienes un sistema profesional de gestión con:
- ✅ Control de inventario
- ✅ Registro de movimientos
- ✅ Gestión de ventas y compras
- ✅ Sistema de cobranza completo
- ✅ Tolerancia a errores
- ✅ Interfaz moderna

---

**¿Dudas o problemas?** Ejecuta `python verify_installation.py` para diagnóstico completo.