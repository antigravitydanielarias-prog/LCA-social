# 🌱 S-LCA Timeline Analysis Dashboard

Aplicación web interactiva para análisis de Ciclos de Vida Sociales (S-LCA) con navegación por fases (Fase 1-5) en timeline lineal.

## 📋 Características

✅ **Timeline interactivo** - Navega linealmente por 5 fases
✅ **Análisis dinámico** - Métricas, territorios, hotspots y tendencias por fase
✅ **Visualizaciones** - Heatmaps, gráficos de barras, líneas temporales
✅ **Carga de datos** - Soporta CSV y Excel
✅ **Exportación** - Descarga matrices y hotspots en CSV

## 🚀 Instalación

### Requisitos previos
- Python 3.8+
- pip

### Pasos

1. **Clonar o descargar el proyecto**
```bash
cd tu_directorio
```

2. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

3. **Ejecutar la aplicación**
```bash
streamlit run slca_timeline_app.py
```

La aplicación se abrirá en tu navegador en `http://localhost:8501`

## 📊 Cómo usar

### Modo Análisis (por defecto)
1. La app carga datos de **ejemplo sintéticos** automáticamente
2. Selecciona una fase en el timeline (botones de Fase 1-5)
3. Explora cuatro pestañas:
   - **Métricas**: Promedios, máximos, mínimos por indicador
   - **Territorios**: Ranking de territorios para esa fase
   - **Hotspots**: Combinaciones fase-territorio con mayor impacto
   - **Tendencias**: Gráfico de evolución a través de todas las fases
4. En la sección global, ve el heatmap completo y comparativas

### Modo Cargar Datos
1. Cambia a **"📤 Cargar datos"** en la parte superior derecha
2. Sube un archivo CSV o Excel
3. **Estructura requerida:**
   - `phase`: Nombre de la fase (ej: "Fase 1")
   - `territory`: Nombre del territorio
   - `indicator`: Nombre del indicador (ej: "horas_trabajo")
   - `raw_value`: Valor numérico medido
   - `unit`: Unidad de medida
   - `weight`: Peso del indicador (0-1)

4. Haz clic en "Usar estos datos" para procesar

### Exportación
- **Descarga Matriz CSV**: Matriz agregada fase × territorio
- **Descarga Hotspots**: Top 20 combinaciones con mayor impacto

## 📁 Archivos

```
.
├── slca_timeline_app.py      # Aplicación principal
├── requirements.txt           # Dependencias Python
└── README.md                  # Este archivo
```

## 🎨 Diseño

- **Color scheme**: Morado/gradiente (#667eea → #764ba2) para interfaz moderna
- **Timeline**: Botones interactivos con feedback visual
- **Tabs**: Organización clara de análisis por fase
- **Responsivo**: Funciona en desktop y tablet

## 📝 Estructura de datos (Ejemplo)

```csv
phase,territory,indicator,raw_value,unit,weight
Fase 1,Territorio A,horas_trabajo,45,h/week,0.4
Fase 1,Territorio A,salario,12.5,USD/h,0.4
Fase 1,Territorio A,accidentes,2,events/year,0.2
Fase 2,Territorio B,horas_trabajo,50,h/week,0.4
...
```

## 🔧 Próximas mejoras planificadas

- [ ] PCA y análisis de sensibilidad (Monte Carlo)
- [ ] Gráficos causales avanzados
- [ ] Comparación entre escenarios
- [ ] Dashboard comparativo temporal
- [ ] Exportación a PDF con reportes

## 📚 Referencia metodológica

Basado en UNEP/SETAC S-LCA Guidelines
- Fases: 1=Extracción, 2=Manufactura, 3=Transporte, 4=Distribución, 5=Fin de vida
- Indicadores: Horas de trabajo, salarios, seguridad, etc.

## 🤝 Contribuciones

Para reportar bugs o sugerencias, contacta al equipo de desarrollo.

## 📄 Licencia

Uso libre para análisis académico y profesional.

---

**Versión**: 1.0 | **Última actualización**: 2025
