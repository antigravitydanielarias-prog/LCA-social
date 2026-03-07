"""
S-LCA Timeline Dashboard
Análisis Social LCA con navegación interactiva por fases (Fase 1-5)
Estructura lineal tipo timeline con análisis dinámico por fase/territorio
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.graph_objects as go
import plotly.express as px
from sklearn.decomposition import PCA
from typing import Dict, Tuple
import warnings
warnings.filterwarnings('ignore')

# ============================================================================
# CONFIG STREAMLIT
# ============================================================================

st.set_page_config(
    page_title="S-LCA Timeline Analysis",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personalizado para timeline elegante
st.markdown("""
<style>
    /* Timeline styling */
    .timeline-container {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin: 40px 0;
        padding: 20px;
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        border-radius: 10px;
    }
    
    .timeline-item {
        flex: 1;
        text-align: center;
        position: relative;
        padding: 15px;
    }
    
    .timeline-item.active {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 8px;
        font-weight: bold;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    
    .timeline-connector {
        height: 3px;
        background: #ddd;
        flex: 0.5;
        margin: 0 5px;
    }
    
    .phase-title {
        color: #667eea;
        font-size: 24px;
        font-weight: bold;
        margin-bottom: 20px;
    }
    
    .metric-card {
        background: white;
        padding: 20px;
        border-radius: 8px;
        border-left: 4px solid #667eea;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        margin: 10px 0;
    }
    
    .hotspot-badge {
        background: #ff6b6b;
        color: white;
        padding: 5px 10px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# FUNCIONES CORE (del script original, mejoradas)
# ============================================================================

@st.cache_data
def load_sample_data():
    """Genera datos sintéticos para demo."""
    phases = [f"Fase {i}" for i in range(1, 6)]
    territories = ["Territorio A", "Territorio B", "Territorio C"]
    indicators = ['horas_trabajo', 'salario', 'accidentes']
    
    rows = []
    rng = np.random.default_rng(42)
    base = np.abs(rng.normal(loc=50, scale=20, size=(len(phases), len(territories))))
    base[-1, :] += 0.35 * base[0, :]
    
    for i, p in enumerate(phases):
        for j, t in enumerate(territories):
            rows.append([p, t, 'horas_trabajo', max(20, base[i, j] + rng.integers(-10, 10)), 'h/week', 0.4])
            rows.append([p, t, 'salario', max(1, base[i, j]/10 + rng.normal(0, 2)), 'USD/h', 0.4])
            rows.append([p, t, 'accidentes', max(0, rng.poisson(lam=max(1, base[i, j]/30))), 'events/year', 0.2])
    
    return pd.DataFrame(rows, columns=['phase', 'territory', 'indicator', 'raw_value', 'unit', 'weight'])


def normalize_minmax(df: pd.DataFrame, group_by: str = 'indicator', score_range=(0, 100)) -> pd.DataFrame:
    """Normaliza min-max por indicador."""
    df = df.copy()
    lo, hi = score_range
    df['score'] = 0.0
    for name, grp in df.groupby(group_by):
        vmin = grp['raw_value'].min()
        vmax = grp['raw_value'].max()
        if vmax == vmin:
            df.loc[grp.index, 'score'] = (hi + lo) / 2.0
        else:
            df.loc[grp.index, 'score'] = lo + (grp['raw_value'] - vmin) * (hi - lo) / (vmax - vmin)
    return df


def aggregate_phase_territory(df: pd.DataFrame, weight_col: str = 'weight') -> pd.DataFrame:
    """Agrega scores por phase x territory."""
    df = df.copy()
    df['weighted'] = df['score'] * df[weight_col]
    agg = df.groupby(['phase', 'territory'])['weighted'].sum().unstack(fill_value=0)
    return agg.round(3)


def get_phase_metrics(df: pd.DataFrame, phase: str) -> Dict:
    """Extrae métricas para una fase específica."""
    phase_df = df[df['phase'] == phase]
    
    metrics = {
        'avg_score': phase_df['score'].mean(),
        'max_score': phase_df['score'].max(),
        'min_score': phase_df['score'].min(),
        'indicators': phase_df['indicator'].unique(),
        'territories': phase_df['territory'].unique(),
    }
    return metrics


def detect_hotspots(matrix: pd.DataFrame, top_n: int = 5) -> pd.DataFrame:
    """Detecta celdas con mayor impacto."""
    s = matrix.stack().reset_index()
    s.columns = ['phase', 'territory', 'impact']
    return s.sort_values('impact', ascending=False).head(top_n)


def create_phase_timeline(current_phase: str, all_phases: list) -> str:
    """Crea HTML para timeline visual."""
    timeline_html = '<div class="timeline-container">'
    
    for i, phase in enumerate(all_phases):
        is_active = phase == current_phase
        active_class = 'active' if is_active else ''
        timeline_html += f'<div class="timeline-item {active_class}">{phase}</div>'
        if i < len(all_phases) - 1:
            timeline_html += '<div class="timeline-connector"></div>'
    
    timeline_html += '</div>'
    return timeline_html


# ============================================================================
# LAYOUT PRINCIPAL
# ============================================================================

def main():
    # HEADER
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown("# 🌱 S-LCA Timeline Analysis")
        st.markdown("*Social Life Cycle Assessment con navegación interactiva por fases*")
    
    with col2:
        st.markdown("")
        mode = st.radio("Modo", ["📊 Análisis", "📤 Cargar datos"], horizontal=True)
    
    st.divider()
    
    # CARGAR DATOS
    if mode == "📤 Cargar datos":
        st.subheader("Carga tu dataset")
        uploaded_file = st.file_uploader("CSV o Excel", type=['csv', 'xlsx', 'xls'])
        
        if uploaded_file:
            if uploaded_file.name.endswith('csv'):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)
            
            st.write("**Preview de datos:**")
            st.dataframe(df.head(10))
            
            if st.checkbox("Usar estos datos"):
                st.session_state['custom_df'] = df
                st.success("✓ Datos cargados. Ve a 'Análisis'")
        
        st.info("El archivo debe tener columnas: phase, territory, indicator, raw_value, unit, weight")
        return
    
    # ========================================================================
    # MODO ANÁLISIS
    # ========================================================================
    
    # Cargar datos (custom o sample)
    if 'custom_df' in st.session_state:
        df_raw = st.session_state['custom_df']
    else:
        df_raw = load_sample_data()
    
    # Procesar datos
    df_norm = normalize_minmax(df_raw, group_by='indicator')
    matrix = aggregate_phase_territory(df_norm)
    
    all_phases = list(matrix.index)
    
    # ========================================================================
    # SELECTOR DE FASE (Timeline interactivo)
    # ========================================================================
    
    st.markdown("### 📍 Selecciona una Fase")
    
    # Timeline visual
    col_buttons = st.columns(len(all_phases))
    current_phase = None
    
    for i, phase in enumerate(all_phases):
        with col_buttons[i]:
            if st.button(phase, width='stretch', key=f"phase_{i}"):
                current_phase = phase
                st.session_state['current_phase'] = phase
    
    # Recuperar fase actual de session_state
    if 'current_phase' in st.session_state:
        current_phase = st.session_state['current_phase']
    else:
        current_phase = all_phases[0]
        st.session_state['current_phase'] = current_phase
    
    st.divider()
    
    # ========================================================================
    # PANEL DE FASE (Contenido dinámico)
    # ========================================================================
    
    st.markdown(f'<p class="phase-title">{current_phase}</p>', unsafe_allow_html=True)
    
    # Obtener datos de la fase
    phase_data = df_norm[df_norm['phase'] == current_phase]
    phase_metrics = get_phase_metrics(df_norm, current_phase)
    
    # TABS por fase
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Métricas", "🗺️ Territorios", "🎯 Hotspots", "📈 Tendencias"])
    
    # TAB 1: MÉTRICAS
    with tab1:
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Promedio de Score", f"{phase_metrics['avg_score']:.1f}", delta=None)
        with col2:
            st.metric("Score Máximo", f"{phase_metrics['max_score']:.1f}")
        with col3:
            st.metric("Score Mínimo", f"{phase_metrics['min_score']:.1f}")
        with col4:
            st.metric("Indicadores", len(phase_metrics['indicators']))
        
        st.markdown("**Desglose por indicador:**")
        ind_summary = phase_data.groupby('indicator')['score'].agg(['mean', 'std', 'count']).round(2)
        st.dataframe(ind_summary, width='stretch')
    
    # TAB 2: TERRITORIOS
    with tab2:
        # Datos por territorio en esta fase
        phase_by_territory = matrix.loc[current_phase]
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Gráfico de barras por territorio
            fig = go.Figure(data=[
                go.Bar(
                    x=phase_by_territory.index,
                    y=phase_by_territory.values,
                    marker_color=['#667eea', '#764ba2', '#f093fb'],
                    text=phase_by_territory.values.round(1),
                    textposition='auto'
                )
            ])
            fig.update_layout(
                title=f"Impacto por Territorio - {current_phase}",
                xaxis_title="Territorio",
                yaxis_title="Score Agregado",
                height=400
            )
            st.plotly_chart(fig, width='stretch')
        
        with col2:
            # Tabla detallada
            st.markdown("**Ranking de Territorios:**")
            ranking = phase_by_territory.sort_values(ascending=False).reset_index()
            ranking.columns = ['Territorio', 'Score']
            ranking['Ranking'] = range(1, len(ranking) + 1)
            st.dataframe(ranking[['Ranking', 'Territorio', 'Score']], width='stretch', hide_index=True)
    
    # TAB 3: HOTSPOTS
    with tab3:
        st.markdown("**Combinaciones Fase-Territorio con Mayor Impacto (Global):**")
        hotspots = detect_hotspots(matrix, top_n=8)
        
        for idx, row in hotspots.iterrows():
            col1, col2 = st.columns([3, 1])
            with col1:
                st.markdown(f"**{row['phase']}** → {row['territory']}")
            with col2:
                st.markdown(f'<span class="hotspot-badge">{row["impact"]:.2f}</span>', unsafe_allow_html=True)
    
    # TAB 4: TENDENCIAS
    with tab4:
        st.markdown("**Evolución a través de las fases:**")
        
        # Gráfico de líneas por territorio
        fig = go.Figure()
        
        for territory in matrix.columns:
            fig.add_trace(go.Scatter(
                x=matrix.index,
                y=matrix[territory],
                mode='lines+markers',
                name=territory,
                line=dict(width=3)
            ))
        
        fig.update_layout(
            title="Trayectoria de Impactos por Territorio",
            xaxis_title="Fase",
            yaxis_title="Score",
            height=400,
            hovermode='x unified'
        )
        st.plotly_chart(fig, width="stretch")
    
    # ========================================================================
    # SECCIÓN GLOBAL (Debajo del selector de fases)
    # ========================================================================
    
    st.divider()
    st.markdown("### 🔍 Análisis Global")
    
    global_col1, global_col2 = st.columns(2)
    
    with global_col1:
        st.markdown("**Heatmap: Fase x Territorio**")
        fig_hm = plt.figure(figsize=(8, 5))
        sns.heatmap(matrix, annot=True, fmt='.1f', cmap='YlGn', cbar_kws={'label': 'Score'})
        plt.title("Matriz de Impactos Normalizados")
        plt.xlabel("Territorio")
        plt.ylabel("Fase")
        st.pyplot(fig_hm, width="stretch")
    
    with global_col2:
        st.markdown("**Comparativa de Territorios (Suma por Territorio)**")
        territory_totals = matrix.sum(axis=0).sort_values(ascending=False)
        fig = go.Figure(data=[
            go.Bar(
                x=territory_totals.index,
                y=territory_totals.values,
                marker_color=['#667eea', '#764ba2', '#f093fb'][:len(territory_totals)],
                text=territory_totals.values.round(1),
                textposition='auto'
            )
        ])
        fig.update_layout(
            title="Impacto Total por Territorio (Suma de Fases)",
            xaxis_title="Territorio",
            yaxis_title="Score Total",
            height=400
        )
        st.plotly_chart(fig, width="stretch")
    
    # ========================================================================
    # DESCARGA DE DATOS
    # ========================================================================
    
    st.divider()
    st.markdown("### 📥 Exportar Resultados")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        csv = matrix.to_csv()
        st.download_button(
            label="📄 Descargar Matriz CSV",
            data=csv,
            file_name="phase_territory_matrix.csv",
            mime="text/csv"
        )
    
    with col2:
        csv_hs = detect_hotspots(matrix, top_n=20).to_csv(index=False)
        st.download_button(
            label="📍 Descargar Hotspots",
            data=csv_hs,
            file_name="hotspots.csv",
            mime="text/csv"
        )
    
    with col3:
        st.info("💾 Los datos se exportan en CSV para análisis posterior")


if __name__ == "__main__":
    main()
