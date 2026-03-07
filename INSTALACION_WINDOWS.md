# 🌱 S-LCA Timeline Dashboard - Guía de Instalación (Windows)

## ⚡ Inicio Rápido (2 minutos)

### Opción 1: Ejecutar con el script batch (RECOMENDADO)

1. **Descarga todos los archivos** en una carpeta:
   - `slca_timeline_app.py`
   - `requirements.txt`
   - `RUN.bat` ← Este archivo

2. **Abre la carpeta** en explorador de archivos

3. **Haz doble clic** en `RUN.bat`
   - Se abrirá automáticamente en tu navegador
   - ¡Listo! Ya puedes usar la aplicación

### Opción 2: Instalación Manual (si tienes problemas)

#### Paso 1: Abre CMD (Símbolo del sistema)
```
Windows + R → escribe "cmd" → Enter
```

#### Paso 2: Ve a la carpeta donde descargaste los archivos
```cmd
cd C:\Users\TU_USUARIO\Downloads\slca_timeline
```
(Reemplaza con tu ruta real)

#### Paso 3: Instala las dependencias
```cmd
pip install -r requirements.txt
```

#### Paso 4: Ejecuta la aplicación
```cmd
streamlit run slca_timeline_app.py
```

**Si todo va bien, verás:**
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

---

## ✅ ¿Funciona?

Si ves el dashboard en tu navegador con:
- Timeline interactivo de fases
- Gráficos y tablas coloridas
- Pestañas dinámicas

**¡Felicidades! Está funcionando correctamente.**

---

## ❌ Solucionar Problemas

### "Streamlit no reconocido" o "comando no encontrado"

**Solución:**
```cmd
python -m pip install streamlit
```

### "Module not found" (alguna librería no está)

**Solución:**
```cmd
pip install --upgrade -r requirements.txt
```

### El navegador no abre automáticamente

**Solución:**
- Abre manualmente: http://localhost:8501
- Si eso no funciona: http://127.0.0.1:8501

### "Permission denied" o acceso denegado

**Solución:**
- Ejecuta CMD como Administrador
- Haz clic derecho en `RUN.bat` → "Ejecutar como administrador"

---

## 📝 Cargar tus propios datos

1. Ve a la pestaña **"📤 Cargar datos"** (arriba a la derecha)

2. Sube tu archivo CSV o Excel con esta estructura:

```
phase,territory,indicator,raw_value,unit,weight
Fase 1,Territorio A,horas_trabajo,45,h/week,0.4
Fase 1,Territorio A,salario,12.5,USD/h,0.4
Fase 1,Territorio A,accidentes,2,events/year,0.2
Fase 2,Territorio B,horas_trabajo,50,h/week,0.4
...
```

3. Haz clic en "Usar estos datos" y listo!

---

## 🎯 Características

✅ Timeline interactivo (Fase 1-5)
✅ 4 análisis por fase (Métricas, Territorios, Hotspots, Tendencias)
✅ Heatmaps y gráficos dinámicos
✅ Detección automática de impactos críticos
✅ Exportación a CSV
✅ Datos de ejemplo incluidos

---

## 📚 Más información

- **README.md**: Documentación completa
- **requirements.txt**: Dependencias necesarias
- **UNEP/SETAC S-LCA Guidelines**: Marco metodológico

---

## 🚀 Próximas mejoras

- [ ] Análisis PCA de sensibilidad
- [ ] Comparación de escenarios
- [ ] Reportes PDF
- [ ] Dashboard temporal (series históricas)

---

**¿Necesitas ayuda?** 
Revisa los warnings en la consola o contacta al equipo de soporte.

**Versión:** 1.0 | **Actualizado:** 2026-03-07
