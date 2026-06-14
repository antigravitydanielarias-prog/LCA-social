# Informe del Sistema — Modelo 2.0 de Evaluación Social del Ciclo de Vida (S-LCA)
### Sistema de validación de transición de fases para proyectos de energía comunitaria en territorios en desarrollo

> **Propósito de este documento:** describir el sistema y anclar cada uno de sus componentes a su literatura académica correspondiente, con palabras clave de búsqueda (español/inglés), para facilitar la localización de referencias en un futuro informe formal.

---

## 1. Resumen ejecutivo

El sistema es un **modelo de evaluación social multidimensional** que decide si un proyecto de energía comunitaria (micro-redes / DER) puede avanzar de una fase de implementación a la siguiente, en función de la **madurez social, institucional y material** del territorio.

No es un Análisis de Ciclo de Vida (LCA) ambiental clásico. Es un **sistema de puertas de decisión (gates)** que combina:

- Indicadores **cognitivos** (lo que la comunidad piensa/percibe),
- Indicadores **operativo-materiales** (lo que existe y funciona físicamente),
- **Contexto territorial** (indicadores socioeconómicos tipo DANE),
- **Memoria temporal** (trayectoria de 12 meses de cada indicador),

y produce un veredicto por unidad de análisis: **`BLOCKED` / `CONDITIONAL` / `ENABLED`**, junto con costo estimado de transición y recomendaciones.

---

## 2. Arquitectura conceptual

| Nivel | Elemento | Detalle |
|-------|----------|---------|
| 1 | **Actores (5)** | Comunidad Local, Gobierno Local, Proveedores Técnicos, Actores Económicos, Actores Externos |
| 2 | **Fases (3)** | F1 Preparación (*Discover & Design*) · F2 Ejecución (*Build & Learn*) · F3 Sostenibilidad (*Operate & Scale*) |
| 3 | **Subcapas (3)** | A Reconocimiento/Diagnóstico · B Evaluación/Planificación · C Alineación/Operacionalización |
| 4 | **Micro-red** | Unidad mínima de análisis = 1 actor × 1 fase × 1 subcapa |

**Dimensiones cognitivas (8):** IA (Aspiraciones), IAT (Apropiación tecnológica), ICI (Confianza institucional), IVC (Identidad cultural), IME (Mentalidad emprendedora), IIN (Normas de género), IPRA (Riesgo climático), ICS (Consumo sostenible).

**Capa operativa-material (IOM):** infraestructura existente, capacidad técnica instalada, recursos disponibles, cadenas productivas, equipamiento.

**Lógica de gate (umbrales actuales):**
- `BLOCKED` si ICI < 40, o IOM < 30, o cualquier dimensión < 25.
- `CONDITIONAL` si pobreza multidimensional > 50 %.
- `ENABLED` en caso contrario.

---

## 3. Estado de implementación (síntesis técnica)

- **Stack:** Python + Streamlit (multipágina), pandas/numpy, plotly, carga vía Excel (openpyxl).
- **Versión activa:** `LCA_SOCIAL_2.1/`. El motor de decisión vive en un **núcleo de Python puro y citable**, `src/modelo_slca/` (`gates.py` + `referencias.py`), independiente de la interfaz.
- **Madurez:** el flujo end-to-end ya es **operativo** sobre el caso real *La Esperanza, Bajo Atrato* (Chocó). Se corrigieron los dos defectos del prototipo: (i) el *crash* de la función integradora y (ii) la interpretación de *datos faltantes* como aprobación — ahora la ausencia de evidencia produce un estado explícito `DATOS_INSUFICIENTES` (precaución, Steel 2015), **nunca** `ENABLED`. Cada umbral del gate arrastra su cita (cierra el hueco §6.1). Cobertura: 14 pruebas (núcleo + integración) en verde. Pendiente para una herramienta *validada*: calibración empírica de umbrales y validación longitudinal (§6).

---

## 4. Anclaje académico — qué buscar y cómo referenciar

Esta es la sección clave para tu búsqueda de literatura. Cada componente del sistema se mapea a un campo establecido con términos de búsqueda.

### 4.1 Marco metodológico raíz: S-LCA
- **Concepto:** evaluación de impactos sociales a lo largo del ciclo de vida, organizada por categorías de *stakeholders*.
- **Referencia base obligada:** *UNEP/SETAC — Guidelines for Social Life Cycle Assessment of Products* (2009) y su actualización (UNEP 2020).
- **Palabras clave:** `Social Life Cycle Assessment`, `S-LCA guidelines UNEP SETAC`, `social impact assessment stakeholder categories`, `evaluación social del ciclo de vida`.

### 4.2 Modelo de puertas/fases (BLOCKED/CONDITIONAL/ENABLED)
- **Concepto análogo:** modelos de decisión por etapas con puntos de control.
- **Referencias:** **Stage-Gate model (Cooper, R.G.)**; **Technology Readiness Levels (TRL)** (Mankins / NASA / ISO 16290).
- **Palabras clave:** `stage-gate decision model`, `technology readiness level TRL`, `gate review process`, `phase-gate project management`.

### 4.3 "Readiness" de actores y comunidades
- **Concepto:** medición de preparación/disposición de una comunidad para una intervención.
- **Referencia:** **Community Readiness Model** (Plested, Edwards & Jumper-Thurman — Tri-Ethnic Center, Colorado State University).
- **Palabras clave:** `community readiness model`, `readiness assessment community intervention`, `stakeholder readiness energy projects`.

### 4.4 Dimensiones cognitivas / aceptación social
- **Concepto:** ICI, IAT, IA, etc. miden percepción, confianza y aceptación social de la tecnología.
- **Referencias clave:** **Wüstenhagen, Wolsink & Bürer (2007)** — "Social acceptance of renewable energy innovation" (modelo de tres dimensiones: socio-política, comunitaria, de mercado); literatura de **energy justice** (Sovacool & Dworkin); **institutional trust**.
- **Palabras clave:** `social acceptance renewable energy`, `community acceptance wind solar`, `energy justice`, `institutional trust energy transition`, `public perception renewable energy`.

### 4.5 Capa operativa-material y transiciones socio-técnicas
- **Concepto:** lo material/infraestructural frente a lo cognitivo → enfoque socio-técnico.
- **Referencias:** **Multi-Level Perspective (MLP) — Frank Geels**; **socio-technical transitions**; **Strategic Niche Management**.
- **Palabras clave:** `socio-technical transitions Geels`, `multi-level perspective energy`, `sustainability transitions`, `niche innovation energy`.

### 4.6 Energía comunitaria / micro-redes / democracia energética
- **Concepto:** el objeto de intervención (proyectos de energía comunitaria, DER, micro-redes).
- **Referencias:** literatura de **community energy / energy communities**, **energy democracy**, **rural electrification**, **just energy transition**.
- **Palabras clave:** `community energy projects`, `energy communities governance`, `community microgrids developing countries`, `rural electrification developing world`, `energy democracy`, `just transition`.

### 4.7 Contexto territorial e indicadores socioeconómicos
- **Concepto:** pobreza multidimensional, informalidad, acceso a internet, desempleo juvenil (proxies DANE).
- **Referencias:** **Índice de Pobreza Multidimensional — Alkire & Foster (OPHI, Oxford)**; metodología **DANE** (Colombia).
- **Palabras clave:** `multidimensional poverty index Alkire Foster`, `OPHI MPI`, `DANE pobreza multidimensional Colombia`, `socioeconomic indicators energy access`.

### 4.8 Decisión multicriterio (lógica de umbrales)
- **Concepto:** combinar múltiples indicadores ponderados en un veredicto → MCDA.
- **Referencias:** **Multi-Criteria Decision Analysis (MCDA)**; **AHP (Saaty)**; aplicaciones de MCDA a planificación energética sostenible.
- **Palabras clave:** `multi-criteria decision analysis renewable energy`, `MCDA sustainable energy planning`, `AHP energy project evaluation`, `weighted indicators decision threshold`.

### 4.9 Memoria temporal / trayectorias
- **Concepto:** seguimiento longitudinal de indicadores (12 meses), tendencias, volatilidad, shocks.
- **Referencias:** **longitudinal social indicators**, **time-series monitoring**, **resilience indicators**.
- **Palabras clave:** `longitudinal indicators social monitoring`, `social resilience time series`, `trajectory analysis community development`.

---

## 5. Bases de datos académicas recomendadas

- **Scopus / Web of Science** — para el núcleo S-LCA, transiciones socio-técnicas, MCDA.
- **ScienceDirect (Elsevier)** — revistas: *Journal of Cleaner Production*, *Energy Research & Social Science*, *Renewable and Sustainable Energy Reviews*, *The International Journal of Life Cycle Assessment*.
- **Google Scholar** — para encadenar citas (botón "citado por") desde Wüstenhagen 2007 y las guías UNEP.
- **OPHI (ophi.org.uk)** — metodología MPI.
- **DANE (dane.gov.co)** — indicadores territoriales Colombia.

**Revistas diana para citar / publicar:** *Energy Research & Social Science* · *Journal of Cleaner Production* · *The International Journal of Life Cycle Assessment* · *Sustainability (MDPI)* · *Energy for Sustainable Development*.

---

## 6. Posibles huecos a respaldar con literatura (para el informe futuro)

1. **Justificación de umbrales** (ICI<40, IOM<30, etc.): hoy son heurísticos. Buscar literatura que respalde umbrales de aceptación social / readiness.
2. **Ponderación de dimensiones:** justificar pesos con MCDA/AHP.
3. **Tratamiento de datos faltantes:** la práctica recomendada es el *principio de precaución* (ausencia de evidencia ≠ aprobación) — buscar literatura de *precautionary principle in decision-making*.
4. **Validación del modelo:** buscar métodos de validación de modelos de evaluación social (estudios de caso, triangulación).

---

*Documento de trabajo generado para apoyo a búsqueda bibliográfica. Sistema: Modelo 2.0 S-LCA / Energía Comunitaria.*
