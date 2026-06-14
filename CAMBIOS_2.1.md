# Cambios — Modelo S-LCA 2.1 (integración del motor de decisión)

**Fecha:** 2026-06-13 · **Rama:** `feat/motor-slca-integracion`

## Qué se hizo
Se *terminó* el flujo end-to-end del prototipo 2.0: el motor de decisión quedó
**integrado a la aplicación, conectado a los datos reales y cubierto por pruebas**.

## Arquitectura (3 capas)
1. **Núcleo de dominio** — `LCA_SOCIAL_2.1/src/modelo_slca/` (`gates.py`,
   `referencias.py`). Python puro, sin UI ni Excel. Única fuente de verdad de la
   lógica de gates; umbrales con cita; `DATOS_INSUFICIENTES` por precaución.
2. **Adaptador** — `LCA_SOCIAL_2.1/src/utils/` (`data_loader.py` lee el esquema
   real de los Excel; `calculations.py` mapea datos → motor → dict de UI).
3. **Presentación** — `streamlit_app.py` + `pages/`.

## Bugs corregidos (informe §3)
- **Crash de la función integradora:** `estimar_confianza` iteraba las *claves*
  del dict en vez de los *valores* (`TypeError`). Corregido.
- **"Datos faltantes = aprobado":** defaults peligrosos (p. ej. ICI ausente → 100)
  permitían habilitar sin evidencia. Ahora lo decide el motor: faltar un dato
  requerido → `DATOS_INSUFICIENTES` (nunca `ENABLED`).
- **Datos no conectados:** los extractores asumían un esquema que los Excel
  reales no tienen (fila de título, contexto en formato largo, IOM ya calculado).
  El nuevo `data_loader` detecta el encabezado y normaliza.

## Resultado con datos reales (La Esperanza, Bajo Atrato)
| Fase | Veredicto | Razón (citada) |
|------|-----------|----------------|
| 1 | `BLOCKED` | ICI=28 < 40 (Wüstenhagen 2007; Edwards 2000) |
| 2 | `CONDITIONAL` | pobreza 67 % > 50 % (Alkire-Foster 2011) |
| 3 | `CONDITIONAL` | pobreza 67 % > 50 % |

Sin datos → `DATOS_INSUFICIENTES` (regresión del bug, cubierta por test).

## Cómo ejecutar
```bash
cd LCA_SOCIAL_2.1
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Cómo probar
```bash
cd LCA_SOCIAL_2.1
pip install -r requirements-dev.txt
python -m pytest tests -v   # 14 pruebas
```

## Limpieza ya aplicada
- Migrado `use_container_width` → `width='stretch'` (sin deprecaciones de Streamlit).
- Plantillas de `data/templates/` regeneradas al esquema real, con generador
  reproducible en `LCA_SOCIAL_2.1/tools/generar_plantillas.py`.

## Pendiente (académico, no bloqueante)
- Calibrar umbrales (AHP, §6.2 del informe) y validación longitudinal (§6.4).
