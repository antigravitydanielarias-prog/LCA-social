# A Multidimensional Social Life Cycle Assessment Model for Phase-Transition Validation in Community Energy Projects

**[Autor(es)]**, *Universidad EAFIT* · dariash1@eafit.edu.co

---

> **Nota de uso:** este es un esqueleto en formato IEEE. El cuerpo está redactado con el contenido del sistema; los `[n]` son marcadores para las referencias que irás encontrando. Al final hay una lista de referencias prellenada con las fuentes ancla sugeridas (completar datos de cita). Cuando esté listo, se puede exportar a la plantilla oficial IEEE (.docx/LaTeX).

---

## Abstract

*Community energy projects in developing territories frequently fail not for technical reasons but due to social, institutional, and material immaturity of the host territory. This paper presents a multidimensional Social Life Cycle Assessment (S-LCA) model that validates phase transitions in community microgrid projects through a gate-based decision system. The model integrates four analytical layers —cognitive dimensions, operative-material capacity, territorial context, and temporal memory— per analysis unit (actor × phase × sublayer), producing a discrete gate state (BLOCKED / CONDITIONAL / ENABLED), an estimated transition cost, and prioritized recommendations. [Resumen de método y hallazgos principales — completar tras resultados.]*

**Index Terms** — Social Life Cycle Assessment, community energy, microgrids, stage-gate decision model, social acceptance, sustainability transitions, multi-criteria decision analysis.

---

## I. Introduction

[Contextualizar el problema: brecha de acceso a energía en territorios en desarrollo; tasa de fracaso de proyectos de energía comunitaria por factores sociales, no técnicos `[ref]`. Justificar la necesidad de evaluar madurez social antes de avanzar fases.]

[Plantear el vacío: las metodologías S-LCA existentes evalúan impactos pero no ofrecen un mecanismo de *decisión de avance* operacional `[ref]`. Enunciar la contribución: un modelo de gates multidimensional con memoria temporal.]

Contribuciones de este trabajo:
- Un modelo de evaluación social que integra capas cognitiva, operativa-material, territorial y temporal.
- Un sistema de puertas de decisión (BLOCKED/CONDITIONAL/ENABLED) con umbrales operacionales.
- [Validación / caso de estudio — completar.]

## II. Related Work / Background

*A. Social Life Cycle Assessment (S-LCA)*
[Marco UNEP/SETAC, categorías de stakeholders `[1]`, `[2]`.]

*B. Social acceptance of renewable energy*
[Modelo de tres dimensiones de Wüstenhagen et al. `[3]`; energy justice `[ref]`.]

*C. Readiness and stage-gate decision models*
[Community Readiness Model `[ref]`; Stage-Gate `[ref]`; TRL `[ref]`.]

*D. Socio-technical transitions*
[Multi-Level Perspective de Geels `[ref]`; community energy / microgrids `[ref]`.]

*E. Multi-criteria decision analysis in energy planning*
[MCDA / AHP aplicado a planificación energética `[ref]`.]

## III. System Model and Methodology

*A. Analytical architecture*
- Cinco actores: Comunidad, Gobierno, Proveedores Técnicos, Actores Económicos, Externos.
- Tres fases (Preparación, Ejecución, Sostenibilidad) × tres subcapas (Reconocimiento, Evaluación, Alineación).
- Unidad mínima (*micro-red*) = actor × fase × subcapa.

*B. Cognitive dimensions (8)*
[IA, IAT, ICI, IVC, IME, IIN, IPRA, ICS — definición y fundamentación en aceptación social `[3]`.]

*C. Operative-material layer (IOM) and socio-technical grounding*
[Infraestructura, capacidad técnica, recursos; vínculo con MLP `[ref]`.]

*D. Territorial context*
[Indicadores socioeconómicos; índice de pobreza multidimensional Alkire-Foster `[ref]`; proxies DANE `[ref]`.]

*E. Temporal memory*
[Series de 12 meses, tendencia, volatilidad, shocks.]

*F. Gate decision logic*
[Umbrales: ICI<40, IOM<30, dimensión<25 → BLOCKED; pobreza>50% → CONDITIONAL; else ENABLED. Fundamentar como esquema MCDA con umbrales `[ref]`. Discutir principio de precaución en datos faltantes `[ref]`.]

*G. Transition cost estimation*
[Costo base por actor × multiplicador por estado de gate + contingencia.]

## IV. Implementation

[Stack: Python/Streamlit, pandas, plotly, carga vía Excel. Arquitectura multipágina (Dashboard, Panel 0, Micro-Red, Series, Config, Export). Estado: prototipo / prueba de concepto.]

## V. Results

[Caso de estudio: aplicar el modelo a un territorio real o simulado. Reportar estados de gate por micro-red, costos de transición, mapa de barreras/activos. Tablas y figuras.]

## VI. Discussion

[Interpretación; limitaciones (umbrales heurísticos pendientes de calibración, validación empírica); sesgo de "datos faltantes → ENABLED" y su corrección bajo principio de precaución; generalización a otros contextos.]

## VII. Conclusion and Future Work

[Síntesis de la contribución; trabajo futuro: calibración de umbrales vía AHP, validación longitudinal, integración con datos DANE en tiempo real.]

---

## References

*(Estilo IEEE — completar datos de cita; las siguientes son las fuentes ancla sugeridas.)*

[1] UNEP/SETAC, *Guidelines for Social Life Cycle Assessment of Products*. Paris: United Nations Environment Programme, 2009.

[2] UNEP, *Guidelines for Social Life Cycle Assessment of Products and Organizations 2020*. Paris: United Nations Environment Programme, 2020.

[3] R. Wüstenhagen, M. Wolsink, and M. J. Bürer, "Social acceptance of renewable energy innovation: An introduction to the concept," *Energy Policy*, vol. 35, no. 5, pp. 2683–2691, 2007.

[4] R. G. Cooper, "Stage-gate systems: A new tool for managing new products," *Business Horizons*, vol. 33, no. 3, pp. 44–54, 1990.

[5] F. W. Geels, "Technological transitions as evolutionary reconfiguration processes: A multi-level perspective and a case-study," *Research Policy*, vol. 31, no. 8–9, pp. 1257–1274, 2002.

[6] S. Alkire and J. Foster, "Counting and multidimensional poverty measurement," *Journal of Public Economics*, vol. 95, no. 7–8, pp. 476–487, 2011.

[7] B. K. Sovacool and M. H. Dworkin, "Energy justice: Conceptual insights and practical applications," *Applied Energy*, vol. 142, pp. 435–444, 2015.

[8] [Community Readiness Model — Plested, Edwards & Jumper-Thurman — completar cita.]

[9] [MCDA / AHP en planificación energética — completar cita.]

[10] [Referencias adicionales que encuentres en la búsqueda.]
