import streamlit as st
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# Configuración de la página
st.set_page_config(
    page_title="Sistema de Recomendación de Videos Infantiles", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS profesional y elegante
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 8px;
        padding: 12px 28px;
        font-size: 15px;
        font-weight: 600;
        border: none;
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
        transition: all 0.3s ease;
        letter-spacing: 0.5px;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(102, 126, 234, 0.5);
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
    
    .card {
        background: white;
        border-radius: 12px;
        padding: 24px;
        margin: 16px 0;
        box-shadow: 0 4px 16px rgba(0,0,0,0.1);
        transition: all 0.3s ease;
    }
    
    .card:hover {
        box-shadow: 0 8px 24px rgba(0,0,0,0.15);
        transform: translateY(-2px);
    }
    
    .header-card {
        background: white;
        border-radius: 16px;
        padding: 32px;
        margin: 24px 0;
        box-shadow: 0 8px 24px rgba(0,0,0,0.12);
        text-align: center;
    }
    
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    
    .recommendation-card {
        background: white;
        border-radius: 12px;
        padding: 20px;
        margin: 12px 0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        transition: all 0.3s ease;
        border-left: 4px solid transparent;
    }
    
    .recommendation-card:hover {
        box-shadow: 0 4px 16px rgba(0,0,0,0.12);
        transform: translateX(4px);
    }
    
    .progress-bar {
        background: #f0f0f0;
        border-radius: 8px;
        height: 8px;
        overflow: hidden;
        margin-top: 12px;
    }
    
    .progress-fill {
        height: 8px;
        border-radius: 8px;
        transition: width 0.5s ease;
    }
    
    h1, h2, h3 {
        color: #1a1a2e;
    }
    
    .sidebar-section {
        background: white;
        border-radius: 12px;
        padding: 20px;
        margin: 16px 0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    }
    
    .stat-label {
        font-size: 14px;
        color: #666;
        margin-bottom: 4px;
    }
    
    .stat-value {
        font-size: 28px;
        font-weight: 700;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

# Título profesional
st.markdown("""
    <div class='header-card'>
        <h1 style='font-size: 42px; margin: 0; color: #667eea; font-weight: 700;'>
            Sistema de Recomendación de Videos Infantiles
        </h1>
        <p style='font-size: 18px; color: #666; margin: 16px 0 0 0; font-weight: 500;'>
            Arquitectura Lambda para Recomendaciones en Tiempo Real
        </p>
    </div>
    """, unsafe_allow_html=True)


# Datos - Videos Musicales Infantiles

videos_musicales = [
    "La Vaca Lola - Granja de Zenón",
    "Bartolito - Granja de Zenón",
    "Baby Shark - Pinkfong",
    "Las Ruedas del Autobús - ChuChu TV",
    "Cinco Monitos - Chu Chu Wa",
    "Canción del Arcoíris - Bebé Juan",
    "Soy una Taza - Cantando con Adriana",
    "Estrellita Dónde Estás - Plim Plim",
    "El Payaso Plin Plin - Gallina Pintadita",
    "La Abeja - Cantajuegos",
    "El León - Pequeño Leo",
    "Los Colores - Pocoyó",
    "El Tren de los Números - Mundo Canticuentos",
    "Do Re Mi - Sonido Kids",
    "La Primavera - El Reino Infantil"
]

usuarios = [
    "Valentina", 
    "Sebastián", 
    "Martina", 
    "Diego", 
    "Camila", 
    "Matías",
    "Lucía",
    "Benjamín"
]

# Inicializar datos en session_state
if 'ratings' not in st.session_state:
    np.random.seed(42)
    st.session_state.ratings = pd.DataFrame(
        np.random.randint(3, 6, size=(len(usuarios), len(videos_musicales))),
        index=usuarios,
        columns=videos_musicales
    )
    st.session_state.similarity = pd.DataFrame(
        cosine_similarity(st.session_state.ratings.T),
        index=videos_musicales,
        columns=videos_musicales
    )
    st.session_state.total_ratings = 0
    st.session_state.history = []

# Sidebar profesional
with st.sidebar:
    st.markdown("""
        <div class='sidebar-section'>
            <h2 style='color: #667eea; text-align: center; margin: 0; font-size: 24px;'>
                Panel de Control
            </h2>
        </div>
        """, unsafe_allow_html=True)
    
    # Métricas
    st.markdown(f"""
        <div class='metric-card'>
            <div class='stat-label'>TOTAL CALIFICACIONES</div>
            <div class='stat-value'>{st.session_state.total_ratings}</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    avg_rating = st.session_state.ratings.values.mean()
    st.markdown(f"""
        <div class='metric-card'>
            <div class='stat-label'>CALIFICACIÓN PROMEDIO</div>
            <div class='stat-value'>{avg_rating:.2f}</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("<div class='sidebar-section'><h3 style='color: #667eea; font-size: 18px;'>Arquitectura Lambda</h3></div>", unsafe_allow_html=True)
    
    st.markdown("<div class='sidebar-section'>", unsafe_allow_html=True)
    st.markdown("**Capa Batch**")
    st.caption("Procesamiento de datos históricos y generación del modelo base de similitud.")
    
    st.markdown("**Capa de Velocidad**")
    st.caption("Captura y procesamiento de eventos en tiempo real.")
    
    st.markdown("**Capa de Servicio**")
    st.caption("Unificación de resultados batch y streaming para respuestas inmediatas.")
    st.markdown("</div>", unsafe_allow_html=True)


tab1, tab2, tab3, tab4 = st.tabs(["Análisis de Datos", "Nueva Calificación", "Recomendaciones", "Métricas"])

with tab1:
    st.markdown("<h2 style='color: white;'>Capa Batch - Análisis Histórico</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### Matriz de Calificaciones")
        st.caption("Historial completo de valoraciones por usuario")
        
        def color_ratings(val):
            if val == 5:
                return 'background-color: #11998e; color: white; font-weight: 600;'
            elif val == 4:
                return 'background-color: #667eea; color: white; font-weight: 600;'
            elif val == 3:
                return 'background-color: #FFA726; color: white; font-weight: 600;'
            else:
                return 'background-color: #E0E0E0; color: black;'
        
        st.dataframe(
            st.session_state.ratings.style.applymap(color_ratings),
            use_container_width=True,
            height=400
        )
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### Usuarios Más Activos")
        st.caption("Top 5 por videos calificados positivamente")
        
        ratings_per_user = st.session_state.ratings.apply(lambda x: (x >= 4).sum(), axis=1).sort_values(ascending=False)
        
        for i, (usuario, count) in enumerate(ratings_per_user.head(5).items(), 1):
            badge = "TOP 1" if i == 1 else "TOP 2" if i == 2 else "TOP 3" if i == 3 else f"TOP {i}"
            color = "#FFD700" if i == 1 else "#C0C0C0" if i == 2 else "#CD7F32" if i == 3 else "#667eea"
            
            st.markdown(f"""
                <div style='background: {color}; padding: 12px 16px; border-radius: 8px; 
                            margin: 8px 0; color: white; display: flex; justify-content: space-between;
                            align-items: center;'>
                    <div>
                        <span style='font-size: 11px; opacity: 0.8;'>{badge}</span>
                        <div style='font-weight: 600;'>{usuario}</div>
                    </div>
                    <div style='font-size: 20px; font-weight: 700;'>{count}</div>
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("### Matriz de Similitud entre Videos")
    st.caption("Basada en similitud coseno de las calificaciones")
    
    st.dataframe(
        st.session_state.similarity.round(3),
        use_container_width=True,
        height=350
    )
    st.markdown("</div>", unsafe_allow_html=True)

with tab2:
    st.markdown("<h2 style='color: white;'>Capa de Velocidad - Ingreso de Datos en Tiempo Real</h2>", unsafe_allow_html=True)
    
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    
    col3, col4, col5 = st.columns([2, 2, 1])
    
    with col3:
        st.markdown("**Usuario**")
        selected_usuario = st.selectbox("Seleccione un usuario", usuarios, key="user_select", label_visibility="collapsed")
    
    with col4:
        st.markdown("**Video Musical**")
        selected_video = st.selectbox("Seleccione un video", videos_musicales, key="video_select", label_visibility="collapsed")
    
    with col5:
        st.markdown("**Calificación**")
        nueva_calificacion = st.slider("", 1, 5, 5, key="rating_slider", label_visibility="collapsed")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col_button = st.columns([3, 1, 3])
    with col_button[1]:
        if st.button("Agregar Calificación", use_container_width=True):
            # Actualizar calificación
            old_rating = st.session_state.ratings.loc[selected_usuario, selected_video]
            st.session_state.ratings.loc[selected_usuario, selected_video] = nueva_calificacion
            
            # Recalcular similitud
            st.session_state.similarity = pd.DataFrame(
                cosine_similarity(st.session_state.ratings.T),
                index=videos_musicales,
                columns=videos_musicales
            )
            
            # Actualizar estadísticas
            st.session_state.total_ratings += 1
            st.session_state.history.append({
                'usuario': selected_usuario,
                'video': selected_video,
                'calificacion': nueva_calificacion
            })
            
            st.success(f"Calificación registrada: {selected_usuario} valoró '{selected_video}' con {nueva_calificacion}/5 estrellas")
            st.rerun()
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Historial reciente
    if st.session_state.history:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### Actividad Reciente")
        
        recent = st.session_state.history[-5:][::-1]
        for entry in recent:
            st.markdown(f"""
                <div style='background: #f8f9fa; padding: 12px; border-radius: 8px; 
                            margin: 8px 0; border-left: 3px solid #667eea;'>
                    <strong>{entry['usuario']}</strong> calificó 
                    <strong>{entry['video']}</strong> con 
                    <strong>{entry['calificacion']}/5</strong>
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)

with tab3:
    st.markdown("<h2 style='color: white;'>Capa de Servicio - Sistema de Recomendaciones</h2>", unsafe_allow_html=True)
    
    col6, col7 = st.columns([1, 2])
    
    with col6:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### Video de Referencia")
        video_base = st.selectbox("Seleccione un video", videos_musicales, key="base_video", label_visibility="collapsed")
        
        st.markdown(f"""
            <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                        color: white; padding: 24px; border-radius: 12px; 
                        text-align: center; margin-top: 20px;'>
                <div style='font-size: 14px; opacity: 0.9; margin-bottom: 8px;'>VIDEO SELECCIONADO</div>
                <div style='font-size: 18px; font-weight: 600;'>{video_base}</div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col7:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### Recomendaciones Personalizadas")
        st.caption("Basadas en similitud de contenido y patrones de visualización")
        
        recommendations = st.session_state.similarity[video_base].sort_values(ascending=False)[1:6]
        
        for i, (video, score) in enumerate(recommendations.items(), 1):
            score_percentage = int(score * 100)
            
            if score >= 0.95:
                color = "#11998e"
                nivel = "Altamente Recomendado"
            elif score >= 0.85:
                color = "#667eea"
                nivel = "Muy Recomendado"
            else:
                color = "#FFA726"
                nivel = "Recomendado"
            
            st.markdown(f"""
            <div class='recommendation-card' style='border-left-color: {color};'>
                <div style='display: flex; justify-content: space-between; align-items: start;'>
                    <div style='flex: 1;'>
                        <div style='font-weight: 600; font-size: 16px; color: #1a1a2e; margin-bottom: 4px;'>
                            {i}. {video}
                        </div>
                        <div style='font-size: 13px; color: {color}; font-weight: 600;'>
                            {nivel}
                        </div>
                        <div style='font-size: 13px; color: #666; margin-top: 4px;'>
                            Índice de similitud: {score_percentage}%
                        </div>
                    </div>
                    <div style='background: {color}; color: white; border-radius: 8px; 
                                padding: 8px 12px; font-weight: 600; font-size: 18px;'>
                        {score_percentage}%
                    </div>
                </div>
                <div class='progress-bar'>
                    <div class='progress-fill' style='width: {score_percentage}%; background: {color};'></div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)

with tab4:
    st.markdown("<h2 style='color: white;'>Métricas del Sistema</h2>", unsafe_allow_html=True)
    
    col8, col9, col10 = st.columns(3)
    
    with col8:
        total_videos = len(videos_musicales)
        st.markdown(f"""
            <div class='card' style='text-align: center;'>
                <div style='font-size: 14px; color: #666; margin-bottom: 8px;'>VIDEOS EN CATÁLOGO</div>
                <div style='font-size: 42px; font-weight: 700; color: #667eea;'>{total_videos}</div>
            </div>
            """, unsafe_allow_html=True)
    
    with col9:
        total_users = len(usuarios)
        st.markdown(f"""
            <div class='card' style='text-align: center;'>
                <div style='font-size: 14px; color: #666; margin-bottom: 8px;'>USUARIOS REGISTRADOS</div>
                <div style='font-size: 42px; font-weight: 700; color: #667eea;'>{total_users}</div>
            </div>
            """, unsafe_allow_html=True)
    
    with col10:
        coverage = (st.session_state.ratings > 0).sum().sum() / (len(usuarios) * len(videos_musicales)) * 100
        st.markdown(f"""
            <div class='card' style='text-align: center;'>
                <div style='font-size: 14px; color: #666; margin-bottom: 8px;'>COBERTURA DE DATOS</div>
                <div style='font-size: 42px; font-weight: 700; color: #667eea;'>{coverage:.0f}%</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Distribución de calificaciones
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("### Distribución de Calificaciones")
    
    rating_counts = {}
    for i in range(1, 6):
        rating_counts[i] = (st.session_state.ratings == i).sum().sum()
    
    df_dist = pd.DataFrame(list(rating_counts.items()), columns=['Calificación', 'Cantidad'])
    st.bar_chart(df_dist.set_index('Calificación'), height=300)
    
    st.markdown("</div>", unsafe_allow_html=True)

# Footer profesional
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""
    <div class='header-card'>
        <div style='color: #667eea; font-size: 16px; font-weight: 600;'>
            Sistema de Recomendación de Videos Infantiles
        </div>
        <div style='color: #999; font-size: 14px; margin-top: 8px;'>
            Arquitectura Lambda • Procesamiento Batch y Streaming
        </div>
    </div>
    """, unsafe_allow_html=True)