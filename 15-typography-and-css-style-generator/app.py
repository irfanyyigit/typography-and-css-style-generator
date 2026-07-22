import streamlit as st

# -----------------------------------------------------------------------------
# 1. PAGE CONFIGURATION & ENTERPRISE CSS
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="UI Style & Typography Studio",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded",
)

# Enterprise Dark-Sidebar CSS (Emoji-Free, Modern Layout)
st.markdown(
    """
    <style>
    .main {
        background-color: #F8FAFC;
    }
    .stApp header {
        background-color: transparent;
    }
    div[data-testid="stSidebar"] {
        background-color: #0F172A;
        color: #FFFFFF;
    }
    div[data-testid="stSidebar"] stMarkdown, 
    div[data-testid="stSidebar"] label, 
    div[data-testid="stSidebar"] span {
        color: #F1F5F9 !important;
    }
    .preview-card-container {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 8px;
        padding: 2.5rem;
        margin-bottom: 1.5rem;
        display: flex;
        align-items: center;
        justify-content: center;
        min-height: 280px;
    }
    .code-block-header {
        font-size: 0.85rem;
        font-weight: 600;
        color: #64748B;
        margin-bottom: 0.5rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    </style>
""",
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# 2. LOCALIZATION DATA (EXACTLY 8 LANGUAGES - DEFAULT: EN)
# -----------------------------------------------------------------------------
TRANSLATIONS = {
    "EN": {
        "title": "Typography & CSS Style Engine",
        "subtitle": "Professional Visual Property Generator & Code Exporter v1.0",
        "lang_select": "System Language",
        "typography_section": "Typography",
        "font_family": "Font Family",
        "font_size": "Font Size (px)",
        "font_weight": "Font Weight",
        "line_height": "Line Height",
        "letter_spacing": "Letter Spacing (px)",
        "text_color": "Text Color",
        "box_section": "Box Styling",
        "bg_color": "Background Color",
        "border_radius": "Border Radius (px)",
        "shadow_section": "Box Shadow Parameters",
        "shadow_x": "Offset X (px)",
        "shadow_y": "Offset Y (px)",
        "shadow_blur": "Blur Radius (px)",
        "shadow_spread": "Spread Radius (px)",
        "shadow_color": "Shadow Color",
        "shadow_opacity": "Shadow Opacity",
        "preview_section": "Live Render Preview",
        "sample_text": "Agile Development Engine",
        "code_section": "Generated Specifications",
        "copy_css": "Pure CSS",
        "copy_tailwind": "Tailwind CSS Classes",
        "preset_select": "Style Presets",
    },
    "TR": {
        "title": "Tipografi ve CSS Stil Motoru",
        "subtitle": "Profesyonel Görsel Özellik Üretici ve Kod Dışa Aktarıcı v1.0",
        "lang_select": "Sistem Dili",
        "typography_section": "Tipografi",
        "font_family": "Yazı Tipi Ailesi",
        "font_size": "Yazı Boyutu (px)",
        "font_weight": "Yazı Kalınlığı",
        "line_height": "Satır Yüksekliği",
        "letter_spacing": "Harf Aralığı (px)",
        "text_color": "Metin Rengi",
        "box_section": "Kutu Stili",
        "bg_color": "Arka Plan Rengi",
        "border_radius": "Köşe Yuvarlama (px)",
        "shadow_section": "Gölge Parametreleri",
        "shadow_x": "X Ekseni Kayma (px)",
        "shadow_y": "Y Ekseni Kayma (px)",
        "shadow_blur": "Bulanıklık Yarıçapı (px)",
        "shadow_spread": "Yayılma Yarıçapı (px)",
        "shadow_color": "Gölge Rengi",
        "shadow_opacity": "Gölge Opaklığı",
        "preview_section": "Canlı Önizleme",
        "sample_text": "Arayüz Tasarım Motoru",
        "code_section": "Üretilen Kod Özellikleri",
        "copy_css": "Saf CSS",
        "copy_tailwind": "Tailwind CSS Sınıfları",
        "preset_select": "Stil Önayarları",
    },
    "DE": {
        "title": "Typografie & CSS-Stil-Engine",
        "subtitle": "Professioneller Generator für visuelle Eigenschaften v1.0",
        "lang_select": "Systemsprache",
        "typography_section": "Typografie",
        "font_family": "Schriftfamilie",
        "font_size": "Schriftgröße (px)",
        "font_weight": "Schriftgewicht",
        "line_height": "Zeilenhöhe",
        "letter_spacing": "Zeichenabstand (px)",
        "text_color": "Textfarbe",
        "box_section": "Box-Styling",
        "bg_color": "Hintergrundfarbe",
        "border_radius": "Eckenradius (px)",
        "shadow_section": "Schattenparameter",
        "shadow_x": "Versatz X (px)",
        "shadow_y": "Versatz Y (px)",
        "shadow_blur": "Unschärferadius (px)",
        "shadow_spread": "Ausbreitungsradius (px)",
        "shadow_color": "Schattenfarbe",
        "shadow_opacity": "Schatten-Deckkraft",
        "preview_section": "Live-Vorschau",
        "sample_text": "Entwicklungs-Engine",
        "code_section": "Generierter Code",
        "copy_css": "Reines CSS",
        "copy_tailwind": "Tailwind CSS-Klassen",
        "preset_select": "Stil-Voreinstellungen",
    },
    "FR": {
        "title": "Moteur de Typographie et Styles CSS",
        "subtitle": "Générateur de Propriétés Visuelles & Exportateur de Code v1.0",
        "lang_select": "Langue du Système",
        "typography_section": "Typographie",
        "font_family": "Police de Caractères",
        "font_size": "Taille de Police (px)",
        "font_weight": "Graisse de Police",
        "line_height": "Hauteur de Ligne",
        "letter_spacing": "Espacement des Lettres (px)",
        "text_color": "Couleur du Texte",
        "box_section": "Style de Boîte",
        "bg_color": "Couleur de Fond",
        "border_radius": "Rayon de Bordure (px)",
        "shadow_section": "Paramètres d'Ombre",
        "shadow_x": "Décalage X (px)",
        "shadow_y": "Décalage Y (px)",
        "shadow_blur": "Rayon de Flou (px)",
        "shadow_spread": "Rayon d'Étalement (px)",
        "shadow_color": "Couleur d'Ombre",
        "shadow_opacity": "Opacité de l'Ombre",
        "preview_section": "Aperçu en Direct",
        "sample_text": "Moteur de Développement",
        "code_section": "Code Généré",
        "copy_css": "CSS Pur",
        "copy_tailwind": "Classes Tailwind CSS",
        "preset_select": "Préréglages de Style",
    },
    "ES": {
        "title": "Motor de Tipografía y Estilos CSS",
        "subtitle": "Generador de Propiedades Visuales y Exportador de Código v1.0",
        "lang_select": "Idioma del Sistema",
        "typography_section": "Tipografía",
        "font_family": "Familia de Fuentes",
        "font_size": "Tamaño de Fuente (px)",
        "font_weight": "Grosor de Fuente",
        "line_height": "Altura de Línea",
        "letter_spacing": "Espaciado de Letras (px)",
        "text_color": "Color de Texto",
        "box_section": "Estilo de Caja",
        "bg_color": "Color de Fondo",
        "border_radius": "Radio de Borde (px)",
        "shadow_section": "Parámetros de Sombra",
        "shadow_x": "Desplazamiento X (px)",
        "shadow_y": "Desplazamiento Y (px)",
        "shadow_blur": "Radio de Desenfoque (px)",
        "shadow_spread": "Radio de Dispersión (px)",
        "shadow_color": "Color de Sombra",
        "shadow_opacity": "Opacidad de Sombra",
        "preview_section": "Vista Previa en Vivo",
        "sample_text": "Motor de Desarrollo",
        "code_section": "Código Generado",
        "copy_css": "CSS Puro",
        "copy_tailwind": "Clases Tailwind CSS",
        "preset_select": "Ajustes Preestablecidos",
    },
    "IT": {
        "title": "Motore di Tipografia e Stili CSS",
        "subtitle": "Generatore di Proprietà Visive ed Esportatore di Codice v1.0",
        "lang_select": "Lingua di Sistema",
        "typography_section": "Tipografia",
        "font_family": "Famiglia di Font",
        "font_size": "Dimensione Font (px)",
        "font_weight": "Peso del Font",
        "line_height": "Altezza Linea",
        "letter_spacing": "Spaziatura Lettere (px)",
        "text_color": "Colore Testo",
        "box_section": "Stile Box",
        "bg_color": "Colore di Sfondo",
        "border_radius": "Raggio Bordo (px)",
        "shadow_section": "Parametri Ombra",
        "shadow_x": "Offset X (px)",
        "shadow_y": "Offset Y (px)",
        "shadow_blur": "Raggio Sfocatura (px)",
        "shadow_spread": "Raggio Diffusione (px)",
        "shadow_color": "Colore Ombra",
        "shadow_opacity": "Opacità Ombra",
        "preview_section": "Anteprima dal Vivo",
        "sample_text": "Motore di Sviluppo",
        "code_section": "Codice Generato",
        "copy_css": "CSS Puro",
        "copy_tailwind": "Classi Tailwind CSS",
        "preset_select": "Preset di Stile",
    },
    "NL": {
        "title": "Typografie & CSS Style Engine",
        "subtitle": "Professionele Visuele Eigenschappengenerator v1.0",
        "lang_select": "Systeemtaal",
        "typography_section": "Typografie",
        "font_family": "Lettertypefamilie",
        "font_size": "Lettergrootte (px)",
        "font_weight": "Lettergewicht",
        "line_height": "Regelhoogte",
        "letter_spacing": "Letterafstand (px)",
        "text_color": "Tekstkleur",
        "box_section": "Box Styling",
        "bg_color": "Achtergrondkleur",
        "border_radius": "Randradius (px)",
        "shadow_section": "Schaduwparameters",
        "shadow_x": "Offset X (px)",
        "shadow_y": "Offset Y (px)",
        "shadow_blur": "Vaginsradius (px)",
        "shadow_spread": "Spreidingsradius (px)",
        "shadow_color": "Schaduwkleur",
        "shadow_opacity": "Schaduwdekking",
        "preview_section": "Live Voorbeeld",
        "sample_text": "Ontwikkelingsengine",
        "code_section": "Gegenereerde Code",
        "copy_css": "Pure CSS",
        "copy_tailwind": "Tailwind CSS-Klassen",
        "preset_select": "Stijl-Voorinstellingen",
    },
    "PL": {
        "title": "Silnik Typografii i Stylów CSS",
        "subtitle": "Profesjonalny Generator Właściwości Wizualnych v1.0",
        "lang_select": "Język Systemu",
        "typography_section": "Typografia",
        "font_family": "Rodzina Czcionek",
        "font_size": "Rozmiar Czcionki (px)",
        "font_weight": "Grubość Czcionki",
        "line_height": "Wysokość Linii",
        "letter_spacing": "Odstęp Między Literami (px)",
        "text_color": "Kolor Tekstu",
        "box_section": "Styl Pudełka",
        "bg_color": "Kolor Tła",
        "border_radius": "Promień Krawędzi (px)",
        "shadow_section": "Parametry Cienia",
        "shadow_x": "Przesunięcie X (px)",
        "shadow_y": "Przesunięcie Y (px)",
        "shadow_blur": "Promień Rozmycia (px)",
        "shadow_spread": "Promień Rozpostarcia (px)",
        "shadow_color": "Kolor Cienia",
        "shadow_opacity": "Przezroczystość Cienia",
        "preview_section": "Podgląd na Żywo",
        "sample_text": "Silnik Programistyczny",
        "code_section": "Wygenerowany Kod",
        "copy_css": "Czysty CSS",
        "copy_tailwind": "Klasy Tailwind CSS",
        "preset_select": "Ustawienia Wstępne",
    },
}

# -----------------------------------------------------------------------------
# 3. HELPER FUNCTIONS & CONVERTERS
# -----------------------------------------------------------------------------
def hex_to_rgba(hex_code: str, opacity: float) -> str:
    """Converts hex color and opacity float to CSS rgba format."""
    hex_code = hex_code.lstrip("#")
    r = int(hex_code[0:2], 16)
    g = int(hex_code[2:4], 16)
    b = int(hex_code[4:6], 16)
    return f"rgba({r}, {g}, {b}, {opacity})"

def generate_tailwind_approximation(size, weight, radius, shadow_y, shadow_blur) -> str:
    """Generates closest Tailwind CSS classes based on numerical inputs."""
    classes = []
    
    # Text Size
    if size <= 12: classes.append("text-xs")
    elif size <= 14: classes.append("text-sm")
    elif size <= 16: classes.append("text-base")
    elif size <= 18: classes.append("text-lg")
    elif size <= 24: classes.append("text-2xl")
    elif size <= 36: classes.append("text-4xl")
    else: classes.append("text-6xl")
    
    # Weight
    weight_map = {300: "font-light", 400: "font-normal", 500: "font-medium", 600: "font-semibold", 700: "font-bold", 800: "font-extrabold"}
    classes.append(weight_map.get(weight, "font-normal"))
    
    # Border Radius
    if radius == 0: classes.append("rounded-none")
    elif radius <= 4: classes.append("rounded-sm")
    elif radius <= 8: classes.append("rounded-md")
    elif radius <= 12: classes.append("rounded-lg")
    elif radius <= 16: classes.append("rounded-xl")
    else: classes.append("rounded-2xl")
    
    # Shadow
    if shadow_y == 0 and shadow_blur == 0: classes.append("shadow-none")
    elif shadow_blur <= 3: classes.append("shadow-sm")
    elif shadow_blur <= 6: classes.append("shadow")
    elif shadow_blur <= 15: classes.append("shadow-md")
    elif shadow_blur <= 25: classes.append("shadow-lg")
    else: classes.append("shadow-2xl")
    
    return " ".join(classes)

# -----------------------------------------------------------------------------
# 4. SIDEBAR CONTROL PANEL
# -----------------------------------------------------------------------------
with st.sidebar:
    st.subheader("System Control Panel")
    
    # Language Selector (Exactly 8 Languages - Default EN)
    lang_code = st.selectbox(
        "Language",
        options=list(TRANSLATIONS.keys()),
        index=0  # Default: EN
    )
    t = TRANSLATIONS[lang_code]
    
    st.markdown("---")
    
    # Typography Controls
    st.subheader(t["typography_section"])
    font_family = st.selectbox(
        t["font_family"],
        options=["Inter, sans-serif", "Roboto, sans-serif", "Playfair Display, serif", "Fira Code, monospace", "System-UI, sans-serif"]
    )
    font_size = st.slider(t["font_size"], min_value=12, max_value=72, value=24, step=1)
    font_weight = st.select_slider(
        t["font_weight"],
        options=[300, 400, 500, 600, 700, 800],
        value=600
    )
    line_height = st.slider(t["line_height"], min_value=1.0, max_value=2.5, value=1.4, step=0.1)
    letter_spacing = st.slider(t["letter_spacing"], min_value=-2.0, max_value=10.0, value=0.0, step=0.5)
    text_color = st.color_picker(t["text_color"], value="#0F172A")
    
    st.markdown("---")
    
    # Box & Radius Controls
    st.subheader(t["box_section"])
    bg_color = st.color_picker(t["bg_color"], value="#FFFFFF")
    border_radius = st.slider(t["border_radius"], min_value=0, max_value=50, value=12, step=1)
    
    st.markdown("---")
    
    # Box Shadow Controls
    st.subheader(t["shadow_section"])
    shadow_x = st.slider(t["shadow_x"], min_value=-50, max_value=50, value=0, step=1)
    shadow_y = st.slider(t["shadow_y"], min_value=-50, max_value=50, value=10, step=1)
    shadow_blur = st.slider(t["shadow_blur"], min_value=0, max_value=100, value=25, step=1)
    shadow_spread = st.slider(t["shadow_spread"], min_value=-20, max_value=50, value=-5, step=1)
    shadow_color = st.color_picker(t["shadow_color"], value="#000000")
    shadow_opacity = st.slider(t["shadow_opacity"], min_value=0.0, max_value=1.0, value=0.10, step=0.01)

# -----------------------------------------------------------------------------
# 5. MAIN DASHBOARD CONTENT
# -----------------------------------------------------------------------------
st.title(t["title"])
st.caption(t["subtitle"])
st.markdown("---")

# Dynamic Preview Box Construction
rgba_shadow = hex_to_rgba(shadow_color, shadow_opacity)
box_shadow_css = f"{shadow_x}px {shadow_y}px {shadow_blur}px {shadow_spread}px {rgba_shadow}"

# CSS Code Construction
pure_css_code = f"""font-family: {font_family};
font-size: {font_size}px;
font-weight: {font_weight};
line-height: {line_height};
letter-spacing: {letter_spacing}px;
color: {text_color};
background-color: {bg_color};
border-radius: {border_radius}px;
box-shadow: {box_shadow_css};"""

tailwind_code = generate_tailwind_approximation(
    font_size, font_weight, border_radius, shadow_y, shadow_blur
)

# Live Interactive Preview
st.subheader(t["preview_section"])

st.markdown(
    f"""
    <div class="preview-card-container">
        <div style="
            font-family: {font_family};
            font-size: {font_size}px;
            font-weight: {font_weight};
            line-height: {line_height};
            letter-spacing: {letter_spacing}px;
            color: {text_color};
            background-color: {bg_color};
            border-radius: {border_radius}px;
            box-shadow: {box_shadow_css};
            padding: 2rem 3rem;
            text-align: center;
            max-width: 100%;
            word-wrap: break-word;
            transition: all 0.15s ease-in-out;
        ">
            {t["sample_text"]}
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("---")

# Code Export Region
st.subheader(t["code_section"])

col1, col2 = st.columns(2)

with col1:
    st.markdown(f'<div class="code-block-header">{t["copy_css"]}</div>', unsafe_allow_html=True)
    st.code(pure_css_code, language="css")

with col2:
    st.markdown(f'<div class="code-block-header">{t["copy_tailwind"]}</div>', unsafe_allow_html=True)
    st.code(tailwind_code, language="html")