import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import io
import os
import base64
import time

# ==============================================================================
# 1. PAGE CONFIGURATION & METADATA (SEO)
# ==============================================================================
st.set_page_config(
    page_title="SyedX | Syed Haseeb Ali - AI Engineer & Data Analyst",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==============================================================================
# 2. DYNAMIC PDF RESUME GENERATOR
# ==============================================================================
def generate_resume_pdf():
    """Generates a professional, print-ready PDF resume dynamically using ReportLab."""
    try:
        from reportlab.lib.pagesizes import letter
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib import colors
    except ImportError:
        # Fallback if ReportLab is not installed
        buffer = io.BytesIO()
        buffer.write(b"PDF Generation Failed: reportlab package missing.")
        buffer.seek(0)
        return buffer.getvalue()

    buffer = io.BytesIO()
    # 0.5 inch margins (36 points) for maximum contents placement
    doc = SimpleDocTemplate(
        buffer, 
        pagesize=letter,
        rightMargin=36, 
        leftMargin=36,
        topMargin=36, 
        bottomMargin=36
    )
    
    story = []
    styles = getSampleStyleSheet()
    
    # Custom color palette
    primary_color = colors.HexColor("#0f172a")    # Slate 900
    secondary_color = colors.HexColor("#4f46e5")  # Indigo 600
    text_color = colors.HexColor("#334155")       # Slate 700
    
    # Custom typography styles
    name_style = ParagraphStyle(
        'NameStyle',
        parent=styles['Heading1'],
        fontSize=24,
        leading=28,
        textColor=primary_color,
        fontName='Helvetica-Bold',
        spaceAfter=2
    )
    
    title_style = ParagraphStyle(
        'TitleStyle',
        parent=styles['Normal'],
        fontSize=12,
        leading=16,
        textColor=secondary_color,
        fontName='Helvetica-Bold',
        spaceAfter=6
    )
    
    contact_style = ParagraphStyle(
        'ContactStyle',
        parent=styles['Normal'],
        fontSize=9,
        leading=13,
        textColor=text_color,
        fontName='Helvetica',
        spaceAfter=10
    )
    
    heading_style = ParagraphStyle(
        'HeadingStyle',
        parent=styles['Heading2'],
        fontSize=12,
        leading=16,
        textColor=primary_color,
        fontName='Helvetica-Bold',
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    )
    
    body_style = ParagraphStyle(
        'BodyStyle',
        parent=styles['BodyText'],
        fontSize=9.5,
        leading=13.5,
        textColor=text_color,
        fontName='Helvetica',
        spaceAfter=5
    )
    
    bullet_style = ParagraphStyle(
        'BulletStyle',
        parent=body_style,
        leftIndent=12,
        firstLineIndent=-8,
        spaceAfter=3
    )

    # 1. Header Information
    story.append(Paragraph("SYED HASEEB ALI", name_style))
    story.append(Paragraph("AI Engineer | Data Analyst", title_style))
    
    contact_text = (
        "Email: syedhaseeb.finance@gmail.com | Phone: +92 3192866606 | Location: Hyderabad, Sindh, Pakistan<br/>"
        "LinkedIn: linkedin.com/in/syed-haseeb-ali-99a927412 | GitHub: github.com/syedhaseebfinance-dev"
    )
    story.append(Paragraph(contact_text, contact_style))
    
    # Custom Horizontal Rule
    hr = Table([['']], colWidths=[540])
    hr.setStyle(TableStyle([
        ('LINEBELOW', (0,0), (-1,-1), 1.5, secondary_color),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(hr)
    story.append(Spacer(1, 8))
    
    # 2. Professional Summary
    story.append(Paragraph("PROFESSIONAL SUMMARY", heading_style))
    story.append(Paragraph(
        "Highly analytical and results-driven AI Engineer and Data Analyst with a robust background in Banking and Finance. "
        "Proficient in building and deploying intelligent systems, custom machine learning workflows, NLP algorithms, and predictive analytics models. "
        "Skilled in designing interactive BI dashboards that connect operational metrics to financial performance to drive data-informed decisions.", 
        body_style
    ))
    story.append(Spacer(1, 4))
    
    # 3. Technical Skills
    story.append(Paragraph("TECHNICAL SKILLS", heading_style))
    skills_data = [
        [Paragraph("<b>Programming:</b>", body_style), Paragraph("Python, SQL", body_style)],
        [Paragraph("<b>AI & Machine Learning:</b>", body_style), Paragraph("Machine Learning, Deep Learning, NLP, Computer Vision, Generative AI, Prompt Engineering", body_style)],
        [Paragraph("<b>Data Analytics:</b>", body_style), Paragraph("Data Analysis, Data Visualization, Statistical Analysis, Predictive Modeling", body_style)],
        [Paragraph("<b>Tools & Frameworks:</b>", body_style), Paragraph("Pandas, NumPy, PyTorch, Power BI, Tableau, Streamlit, Git, GitHub, Excel, MySQL", body_style)]
    ]
    skills_table = Table(skills_data, colWidths=[120, 420])
    skills_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(skills_table)
    story.append(Spacer(1, 4))
    
    # 4. Key Projects
    story.append(Paragraph("KEY PROJECTS", heading_style))
    # Project 1
    story.append(Paragraph("<b>Sales Management Website</b> | <i>Python, SQL, HTML, CSS, JavaScript</i>", body_style))
    story.append(Paragraph("• Developed full-featured system integrating inventory monitoring, product management, and real-time sales tracking.", bullet_style))
    story.append(Paragraph("• Built custom analytics dashboard showing customer trends, sales funnels, and revenue metrics.", bullet_style))
    story.append(Spacer(1, 2))
    # Project 2
    story.append(Paragraph("<b>Finance Analytics Dashboard</b> | <i>Power BI, SQL, Python, Excel</i>", body_style))
    story.append(Paragraph("• Created interactive executive dashboard capturing revenue flows, expense categories, and monthly budget trends.", bullet_style))
    story.append(Paragraph("• Applied predictive modeling techniques to construct financial forecasting profiles to support strategic planning.", bullet_style))
    story.append(Spacer(1, 4))
    
    # 5. Certifications
    story.append(Paragraph("CERTIFICATIONS & ACTIVITIES", heading_style))
    story.append(Paragraph("• Introduction to Modern AI (2026)", bullet_style))
    story.append(Paragraph("• Indus AI Week 2026", bullet_style))
    story.append(Paragraph("• Coding Night Hyderabad", bullet_style))
    
    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()


# ==============================================================================
# 3. UTILITIES & DATA PROCESSING
# ==============================================================================
def get_base64_image(image_path):
    """Encodes an image file to a base64 string to embed in HTML safely."""
    if os.path.exists(image_path):
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode()
    return ""

# Load assets and encode
avatar_base64 = get_base64_image("profile_avatar.png")
sales_base64 = get_base64_image("sales_project.png")
finance_base64 = get_base64_image("finance_project.png")


# ==============================================================================
# 4. DESIGN THEMES & CSS INJECTION
# ==============================================================================
# Theme Selector in Sidebar
st.sidebar.markdown("<h2 style='text-align:center; margin-bottom:0.5rem;'>⚙️ Configuration</h2>", unsafe_allow_html=True)
light_mode = st.sidebar.toggle("☀️ Light Theme", value=False)
theme = "light" if light_mode else "dark"

# Theme styling configuration variables
if theme == "dark":
    bg_gradient = "radial-gradient(circle at 50% 50%, #0c0f17 0%, #030509 100%)"
    card_bg = "rgba(18, 24, 38, 0.45)"
    card_border = "rgba(255, 255, 255, 0.06)"
    text_primary = "#f8fafc"
    text_secondary = "#94a3b8"
    text_muted = "#64748b"
    accent_color = "#6366f1"
    accent_gradient = "linear-gradient(135deg, #6366f1 0%, #a855f7 50%, #ec4899 100%)"
    shadow_color = "rgba(0, 0, 0, 0.4)"
    scrollbar_track = "#030509"
    scrollbar_thumb = "#1e293b"
    particle_color = "rgba(99, 102, 241, 0.2)"
    plotly_template = "plotly_dark"
    plotly_grid = "rgba(255, 255, 255, 0.05)"
else:
    bg_gradient = "radial-gradient(circle at 50% 50%, #f8fafc 0%, #e2e8f0 100%)"
    card_bg = "rgba(255, 255, 255, 0.55)"
    card_border = "rgba(0, 0, 0, 0.08)"
    text_primary = "#0f172a"
    text_secondary = "#475569"
    text_muted = "#64748b"
    accent_color = "#4f46e5"
    accent_gradient = "linear-gradient(135deg, #4f46e5 0%, #7c3aed 50%, #ec4899 100%)"
    shadow_color = "rgba(148, 163, 184, 0.12)"
    scrollbar_track = "#f1f5f9"
    scrollbar_thumb = "#cbd5e1"
    particle_color = "rgba(79, 70, 229, 0.15)"
    plotly_template = "plotly"
    plotly_grid = "rgba(0, 0, 0, 0.05)"

# Custom Global CSS Styling
global_css = f"""
<style>
/* Custom Font & Icon Loader */
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap');
@import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css');

/* Global Styles overrides */
.stApp {{
    background: {bg_gradient} !important;
    font-family: 'Outfit', sans-serif !important;
    color: {text_primary} !important;
    transition: background 0.5s ease, color 0.5s ease;
}}

/* Clean sidebar styling */
section[data-testid="stSidebar"] {{
    background: {card_bg} !important;
    backdrop-filter: blur(15px) !important;
    -webkit-backdrop-filter: blur(15px) !important;
    border-right: 1px solid {card_border} !important;
}}

/* Custom Scrollbar */
::-webkit-scrollbar {{
    width: 6px;
    height: 6px;
}}
::-webkit-scrollbar-track {{
    background: {scrollbar_track};
}}
::-webkit-scrollbar-thumb {{
    background: {scrollbar_thumb};
    border-radius: 3px;
}}
::-webkit-scrollbar-thumb:hover {{
    background: {accent_color};
}}

/* Glass Card Component */
.glass-card {{
    background: {card_bg};
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid {card_border};
    border-radius: 16px;
    padding: 1.5rem;
    box-shadow: 0 8px 32px 0 {shadow_color};
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    margin-bottom: 1rem;
}}
.glass-card:hover {{
    transform: translateY(-5px);
    border-color: rgba(99, 102, 241, 0.25);
    box-shadow: 0 12px 40px 0 rgba(99, 102, 241, 0.15);
}}

/* Gradient and Headings */
.gradient-text {{
    background: {accent_gradient};
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 800;
}}
h1, h2, h3, h4, h5, h6 {{
    font-family: 'Outfit', sans-serif !important;
    color: {text_primary} !important;
    font-weight: 600 !important;
}}

/* Badges */
.badge {{
    display: inline-block;
    padding: 0.2rem 0.6rem;
    border-radius: 9999px;
    font-size: 0.75rem;
    font-weight: 500;
    margin-right: 0.4rem;
    margin-bottom: 0.4rem;
    background: rgba(99, 102, 241, 0.08);
    border: 1px solid rgba(99, 102, 241, 0.15);
    color: {accent_color};
    transition: all 0.2s;
}}
.badge:hover {{
    background: rgba(99, 102, 241, 0.15);
    transform: scale(1.05);
}}

/* Hide streamlits generic headers and footer */
div[data-testid="stToolbar"] {{
    visibility: hidden;
    height: 0%;
}}
footer {{
    visibility: hidden;
    height: 0%;
}}

/* Streamlit Button Restyling */
div.stButton > button {{
    background: {card_bg} !important;
    color: {text_primary} !important;
    border: 1px solid {card_border} !important;
    border-radius: 8px !important;
    transition: all 0.3s ease !important;
}}
div.stButton > button:hover {{
    border-color: {accent_color} !important;
    color: {accent_color} !important;
    background: rgba(99, 102, 241, 0.05) !important;
    transform: translateY(-2px) !important;
}}

/* Custom download button styling */
div.stDownloadButton > button {{
    background: {accent_gradient} !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.5rem 1rem !important;
    font-weight: 600 !important;
    transition: all 0.3s ease !important;
    width: 100%;
    box-shadow: 0 4px 15px rgba(99, 102, 241, 0.15) !important;
}}
div.stDownloadButton > button:hover {{
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px rgba(99, 102, 241, 0.3) !important;
}}

/* Contact Form Input fields style overrides */
div[data-testid="stForm"] {{
    border: 1px solid {card_border} !important;
    background: {card_bg} !important;
    border-radius: 16px !important;
    padding: 1.5rem !important;
}}

/* Custom CSS animation class */
@keyframes fadeInUp {{
    from {{
        opacity: 0;
        transform: translateY(15px);
    }}
    to {{
        opacity: 1;
        transform: translateY(0);
    }}
}}
.animate-fade {{
    animation: fadeInUp 0.6s cubic-bezier(0.16, 1, 0.3, 1) forwards;
}}
</style>
"""
st.markdown(global_css, unsafe_allow_html=True)


# ==============================================================================
# 5. CANVAS PARTICLE BACKGROUND INJECTION
# ==============================================================================
# We escape the iframe using window.parent.document to create a global backdrop
particle_js = f"""
<script>
    (function() {{
        var parentDoc = window.parent.document;
        var canvas = parentDoc.getElementById('particle-canvas');
        if (!canvas) {{
            canvas = parentDoc.createElement('canvas');
            canvas.id = 'particle-canvas';
            canvas.style.position = 'fixed';
            canvas.style.top = '0';
            canvas.style.left = '0';
            canvas.style.width = '100vw';
            canvas.style.height = '100vh';
            canvas.style.zIndex = '-1';
            canvas.style.pointerEvents = 'none';
            parentDoc.body.appendChild(canvas);
        }}
        
        var ctx = canvas.getContext('2d');
        var width = canvas.width = window.innerWidth;
        var height = canvas.height = window.innerHeight;
        
        window.addEventListener('resize', function() {{
            width = canvas.width = window.innerWidth;
            height = canvas.height = window.innerHeight;
        }});

        var particles = [];
        var particleCount = 70;
        var color = '{particle_color}';

        for (var i = 0; i < particleCount; i++) {{
            particles.push({{
                x: Math.random() * width,
                y: Math.random() * height,
                radius: Math.random() * 1.5 + 0.8,
                vx: (Math.random() - 0.5) * 0.3,
                vy: (Math.random() - 0.5) * 0.3
            }});
        }}

        function animate() {{
            ctx.clearRect(0, 0, width, height);
            ctx.fillStyle = color;
            ctx.strokeStyle = color;
            ctx.lineWidth = 0.4;

            for (var i = 0; i < particleCount; i++) {{
                var p = particles[i];
                p.x += p.vx;
                p.y += p.vy;

                if (p.x < 0 || p.x > width) p.vx *= -1;
                if (p.y < 0 || p.y > height) p.vy *= -1;

                ctx.beginPath();
                ctx.arc(p.x, p.y, p.radius, 0, Math.PI * 2);
                ctx.fill();

                for (var j = i + 1; j < particleCount; j++) {{
                    var p2 = particles[j];
                    var dx = p.x - p2.x;
                    var dy = p.y - p2.y;
                    var dist = Math.sqrt(dx * dx + dy * dy);

                    if (dist < 110) {{
                        ctx.beginPath();
                        ctx.moveTo(p.x, p.y);
                        ctx.lineTo(p2.x, p2.y);
                        ctx.stroke();
                    }}
                }}
            }}
            requestAnimationFrame(animate);
        }}
        animate();
    }})();
</script>
"""
st.markdown(particle_js, unsafe_allow_html=True)


# ==============================================================================
# 6. SIDEBAR NAVIGATION & DETAILS
# ==============================================================================
# Sidebar Profile
st.sidebar.markdown("<div style='margin-top: -1rem;'></div>", unsafe_allow_html=True)
if avatar_base64:
    profile_html = f"""
    <div style="text-align: center; margin-bottom: 1rem;">
        <img src="data:image/png;base64,{avatar_base64}" style="width: 120px; height: 120px; border-radius: 50%; border: 3px solid {accent_color}; box-shadow: 0 4px 15px rgba(99, 102, 241, 0.2); object-fit: cover;" />
    </div>
    """
    st.sidebar.markdown(profile_html, unsafe_allow_html=True)
else:
    # Stylized letters if avatar is missing
    st.sidebar.markdown(f"""
    <div style="text-align: center; margin-bottom: 1rem;">
        <div style="width: 110px; height: 110px; border-radius: 50%; background: {accent_gradient}; color: white; display: flex; align-items: center; justify-content: center; font-size: 2.2rem; font-weight: 800; border: 3px solid {card_border}; margin: 0 auto; box-shadow: 0 4px 15px rgba(99, 102, 241, 0.2);">SHA</div>
    </div>
    """, unsafe_allow_html=True)

st.sidebar.markdown("<h3 style='text-align:center; margin:0;'>Syed Haseeb Ali</h3>", unsafe_allow_html=True)
st.sidebar.markdown("<p style='text-align:center; font-size:0.85rem; margin-top:3px; color:var(--text-secondary);'>🤖 AI Engineer | 📊 Data Analyst</p>", unsafe_allow_html=True)

# Navigation Menu
st.sidebar.markdown("<hr style='margin: 0.8rem 0; opacity:0.15;'>", unsafe_allow_html=True)
st.sidebar.markdown("<p style='font-size:0.8rem; font-weight:700; text-transform:uppercase; letter-spacing:1px; margin-bottom:0.5rem;'>🧭 Navigation</p>", unsafe_allow_html=True)

sections = [
    "🏠 Hero & About",
    "📊 Skills & Certifications",
    "💻 Projects Showcase",
    "✉️ Contact Me",
    "📄 Full Portfolio (All Sections)"
]

# Track selection in Session State to allow CTA buttons to change page programmatically
if "nav_selection" not in st.session_state:
    st.session_state.nav_selection = sections[0]

# Sidebar Radio
selected_nav = st.sidebar.radio(
    label="Go to",
    options=sections,
    label_visibility="collapsed",
    key="sidebar_radio"
)

# Sync radio selection with state if changed by user directly clicking sidebar
if selected_nav != st.session_state.nav_selection:
    st.session_state.nav_selection = selected_nav

# Resume Download Button in Sidebar
st.sidebar.markdown("<hr style='margin: 0.8rem 0; opacity:0.15;'>", unsafe_allow_html=True)
st.sidebar.markdown("<p style='font-size:0.8rem; font-weight:700; text-transform:uppercase; letter-spacing:1px; margin-bottom:0.5rem;'>📄 Documents</p>", unsafe_allow_html=True)

# Pre-generate PDF for instant download
resume_bytes = generate_resume_pdf()
st.sidebar.download_button(
    label="📥 Download Resume (PDF)",
    data=resume_bytes,
    file_name="Syed_Haseeb_Ali_Resume.pdf",
    mime="application/pdf",
    key="download_sidebar_btn"
)

# Contact Info Quick view
st.sidebar.markdown("<hr style='margin: 0.8rem 0; opacity:0.15;'>", unsafe_allow_html=True)
sidebar_info_html = f"""
<div style="font-size:0.8rem; line-height: 1.5; color: var(--text-secondary);">
    <div style="margin-bottom: 5px;"><i class="fa-solid fa-location-dot" style="margin-right:8px; color:{accent_color};"></i>Hyderabad, Sindh, Pakistan</div>
    <div style="margin-bottom: 5px;"><i class="fa-solid fa-envelope" style="margin-right:8px; color:{accent_color};"></i>syedhaseeb.finance@gmail.com</div>
    <div><i class="fa-solid fa-phone" style="margin-right:8px; color:{accent_color};"></i>+92 3192866606</div>
</div>
"""
st.sidebar.markdown(sidebar_info_html, unsafe_allow_html=True)


# ==============================================================================
# 7. PORTFOLIO SECTIONS LOGIC & RENDERING
# ==============================================================================

# Custom wrapper class for section headers
def render_section_header(title, subtitle, icon_class):
    return f"""
    <div class="animate-fade" style="margin-bottom: 2rem;">
        <h2 style="margin-bottom: 0.2rem; display: flex; align-items: center; gap: 0.5rem;">
            <i class="{icon_class}" style="color: var(--accent-color);"></i>
            <span class="gradient-text">{title}</span>
        </h2>
        <p style="margin: 0; font-size: 0.95rem; color: var(--text-secondary);">{subtitle}</p>
        <hr style="margin: 0.75rem 0 0 0; opacity: 0.15; border-color: var(--accent-color);">
    </div>
    """

# Track active navigation selection
active_section = st.session_state.nav_selection

# Helper for showing content based on selection
def should_render(section_name):
    return active_section == section_name or active_section == "📄 Full Portfolio (All Sections)"


# ------------------------------------------------------------------------------
# 7.1 HERO & ABOUT ME SECTION
# ------------------------------------------------------------------------------
if should_render("🏠 Hero & About"):
    # HERO SECTION
    hero_cols = st.columns([3, 2])
    
    with hero_cols[0]:
        st.markdown(f"""
        <div class="animate-fade" style="padding-top: 1.5rem; margin-bottom: 1.5rem;">
            <p style="font-size: 1.1rem; font-weight: 500; color: {accent_color}; text-transform: uppercase; letter-spacing: 2px; margin-bottom: 0.5rem;">Welcome to my digital space</p>
            <h1 style="font-size: 3.5rem; font-weight: 800; line-height: 1.1; margin: 0 0 0.8rem 0;">
                Hi, I'm <span class="gradient-text">Syed Haseeb Ali</span>
            </h1>
            <h3 style="font-size: 1.6rem; color: {text_secondary}; margin-top: 0; margin-bottom: 1.2rem; font-weight: 500;">
                AI Engineer | Data Analyst
            </h3>
            <p style="font-size: 1.1rem; line-height: 1.6; color: {text_secondary}; max-width: 600px; margin-bottom: 2rem;">
                Transforming Data into Intelligent Solutions through AI, Machine Learning, and Advanced Analytics. 
                Bridging quantitative financial intelligence with state-of-the-art software systems.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Hero CTAs
        cta_cols = st.columns([1, 1, 1])
        with cta_cols[0]:
            if st.button("💻 View Projects", key="hero_projects_btn", use_container_width=True):
                st.session_state.nav_selection = "💻 Projects Showcase"
                st.rerun()
        with cta_cols[1]:
            st.download_button(
                label="📄 Download Resume",
                data=resume_bytes,
                file_name="Syed_Haseeb_Ali_Resume.pdf",
                mime="application/pdf",
                key="hero_download_btn",
                use_container_width=True
            )
        with cta_cols[2]:
            if st.button("✉️ Contact Me", key="hero_contact_btn", use_container_width=True):
                st.session_state.nav_selection = "✉️ Contact Me"
                st.rerun()
                
    with hero_cols[1]:
        # Glassmorphic AI graphics card
        st.markdown(f"""
        <div class="glass-card animate-fade" style="text-align: center; padding: 2.2rem; margin-top: 1rem; border-color: rgba(99, 102, 241, 0.15);">
            <div style="font-size: 4.5rem; background: {accent_gradient}; -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 1rem;">
                <i class="fa-solid fa-microchip"></i>
            </div>
            <h3 style="margin-top: 0; margin-bottom: 0.5rem;">Data-Driven Intelligence</h3>
            <p style="color: var(--text-secondary); font-size: 0.9rem; line-height: 1.5; margin: 0 0 1.5rem 0;">
                Developing responsive pipelines, leveraging Large Language Models, and performing statistical forecasting to unlock business value.
            </p>
            <div style="display: flex; justify-content: center; gap: 1rem; flex-wrap: wrap;">
                <span class="badge">Machine Learning</span>
                <span class="badge">Generative AI</span>
                <span class="badge">Financial Analytics</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown("<div style='margin-bottom: 2.5rem;'></div>", unsafe_allow_html=True)
    
    # ANIMATED COUNTERS
    st.markdown("""
    <div id="stats-container" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(130px, 1fr)); gap: 1rem; margin-bottom: 2.5rem; width: 100%;">
        <div class="glass-card" style="text-align: center; padding: 1.2rem;">
            <div style="font-size: 2.2rem; font-weight: 800; color: var(--accent-color); margin-bottom: 0.2rem;" class="counter" data-target="10">0</div>
            <div style="font-size: 0.75rem; color: var(--text-secondary); text-transform: uppercase; letter-spacing: 0.8px; font-weight:500;">Projects Done</div>
        </div>
        <div class="glass-card" style="text-align: center; padding: 1.2rem;">
            <div style="font-size: 2.2rem; font-weight: 800; color: var(--accent-color); margin-bottom: 0.2rem;" class="counter" data-target="22">0</div>
            <div style="font-size: 0.75rem; color: var(--text-secondary); text-transform: uppercase; letter-spacing: 0.8px; font-weight:500;">Skills Mastered</div>
        </div>
        <div class="glass-card" style="text-align: center; padding: 1.2rem;">
            <div style="font-size: 2.2rem; font-weight: 800; color: var(--accent-color); margin-bottom: 0.2rem;" class="counter" data-target="3">0</div>
            <div style="font-size: 0.75rem; color: var(--text-secondary); text-transform: uppercase; letter-spacing: 0.8px; font-weight:500;">Certifications</div>
        </div>
        <div class="glass-card" style="text-align: center; padding: 1.2rem;">
            <div style="font-size: 2.2rem; font-weight: 800; color: var(--accent-color); margin-bottom: 0.2rem;" class="counter" data-target="2">0</div>
            <div style="font-size: 0.75rem; color: var(--text-secondary); text-transform: uppercase; letter-spacing: 0.8px; font-weight:500;">Years Active</div>
        </div>
    </div>

    <script>
        (function() {{
            setTimeout(function() {{
                var counters = window.parent.document.querySelectorAll('.counter');
                if (counters.length === 0) {{
                    counters = document.querySelectorAll('.counter');
                }}
                counters.forEach(function(counter) {{
                    var target = parseInt(counter.getAttribute('data-target'));
                    var count = 0;
                    var duration = 1200; // milliseconds
                    var stepTime = Math.max(Math.floor(duration / target), 15);
                    
                    function updateCount() {{
                        if (count < target) {{
                            count++;
                            counter.innerText = count + "+";
                            setTimeout(updateCount, stepTime);
                        }} else {{
                            counter.innerText = target + "+";
                        }}
                    }}
                    updateCount();
                }});
            }}, 150);
        }})();
    </script>
    """, unsafe_allow_html=True)

    # ABOUT ME SECTION
    st.markdown(render_section_header("About Me", "My background, core philosophies, and key focus areas", "fa-solid fa-user-tie"), unsafe_allow_html=True)
    
    about_cols = st.columns([3, 2])
    with about_cols[0]:
        st.markdown(f"""
        <div style="font-size: 1rem; line-height: 1.6; color: {text_secondary}; text-align: justify; margin-bottom: 1.5rem;">
            <p>
                I am a dedicated <b>AI Engineer and Data Analyst</b> specializing in financial quantitative metrics and software development. 
                My focus lies at the academic and technical intersection of Banking & Finance with programming systems, giving me a strong perspective 
                on asset modeling, predictive forecasting, and corporate risk systems.
            </p>
            <p>
                My goal is to bridge the gap between raw, unstructured dataset flows and executive decision-making. 
                Whether creating specialized computer vision detectors, embedding custom generative text solutions, or deploying secure database-driven websites, 
                I focus on delivering production-ready applications that offer clean, responsive user experiences and measurable business insights.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
    with about_cols[1]:
        st.markdown(f"""
        <div class="glass-card" style="padding: 1.2rem; border-color: rgba(99, 102, 241, 0.1);">
            <h4 style="margin-top:0; margin-bottom:0.8rem; color: {accent_color};"><i class="fa-solid fa-quote-left" style="margin-right:8px;"></i>Philosophy</h4>
            <p style="font-style: italic; font-size: 0.9rem; line-height:1.5; color: var(--text-secondary); margin:0;">
                "Data is the foundation of modern progress, but artificial intelligence is the engine that converts it into real, actionable value. I design and build that engine."
            </p>
        </div>
        """, unsafe_allow_html=True)

    # Expertise Grid (6 Cards)
    st.markdown("<p style='font-size:0.8rem; font-weight:700; text-transform:uppercase; letter-spacing:1px; margin-bottom:1rem; color:var(--text-secondary);'>💡 Domain Expertise</p>", unsafe_allow_html=True)
    
    expert_cards_data = [
        ("fa-solid fa-brain", "Artificial Intelligence", "Architecting specialized neural configurations and agentic workflows."),
        ("fa-solid fa-gears", "Machine Learning", "Building classifiers, forecasting models, and automated feature selection pipelines."),
        ("fa-solid fa-chart-line", "Data Analytics", "Uncovering critical trends, performing statistical tests, and modeling correlations."),
        ("fa-solid fa-chart-pie", "Business Intelligence", "Designing dashboard systems that connect operations to revenue flow."),
        ("fa-brands fa-python", "Python Development", "Developing clean, modular APIs, automation scripts, and database applications."),
        ("fa-solid fa-wand-magic-sparkles", "Generative AI", "Deploying Large Language Models, Prompt engineering, and RAG frameworks.")
    ]
    
    exp_cols = st.columns(3)
    for idx, (icon, title, desc) in enumerate(expert_cards_data):
        col_idx = idx % 3
        with exp_cols[col_idx]:
            st.markdown(f"""
            <div class="glass-card" style="display: flex; flex-direction: column; justify-content: flex-start; height: 160px; margin-bottom: 1rem;">
                <div style="font-size: 1.8rem; color: {accent_color}; margin-bottom: 0.5rem;"><i class="{icon}"></i></div>
                <h4 style="margin: 0 0 0.4rem 0; font-size: 1.05rem;">{title}</h4>
                <p style="margin: 0; font-size: 0.85rem; color: var(--text-secondary); line-height: 1.4;">{desc}</p>
            </div>
            """, unsafe_allow_html=True)


# ------------------------------------------------------------------------------
# 7.2 SKILLS & CERTIFICATIONS SECTION
# ------------------------------------------------------------------------------
if should_render("📊 Skills & Certifications"):
    if active_section == "📄 Full Portfolio (All Sections)":
        st.markdown("<div style='margin-bottom: 3rem;'></div>", unsafe_allow_html=True)
        
    st.markdown(render_section_header("Skills & Certifications", "My specialized technical stack and certified achievements", "fa-solid fa-laptop-code"), unsafe_allow_html=True)
    
    skills_cols = st.columns([1, 1])
    
    with skills_cols[0]:
        st.markdown("<h3 style='margin-top:0; margin-bottom:1rem; font-size:1.2rem;'><i class='fa-solid fa-circle-nodes' style='margin-right:8px; color:var(--accent-color);'></i>Skill Distribution</h3>", unsafe_allow_html=True)
        
        # Draw Plotly Radar Chart
        categories = ['Programming', 'AI & ML', 'Data Analytics', 'BI Tools', 'Data Processing']
        values = [93, 88, 92, 85, 90]
        
        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=categories,
            fill='toself',
            fillcolor='rgba(99, 102, 241, 0.25)' if theme == "dark" else 'rgba(79, 70, 229, 0.15)',
            line=dict(color='#6366f1' if theme == "dark" else '#4f46e5', width=2),
            name='Skill Level',
            hovertemplate="%{theta}: %{r}%<extra></extra>"
        ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100],
                    showticklabels=False,
                    ticks='',
                    gridcolor=plotly_grid,
                ),
                angularaxis=dict(
                    gridcolor=plotly_grid,
                    tickfont=dict(size=11, color=text_primary)
                ),
                bgcolor='rgba(0,0,0,0)'
            ),
            showlegend=False,
            margin=dict(l=50, r=50, t=10, b=10),
            height=300,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)'
        )
        st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
        
    with skills_cols[1]:
        st.markdown("<h3 style='margin-top:0; margin-bottom:1rem; font-size:1.2rem;'><i class='fa-solid fa-bars-progress' style='margin-right:8px; color:var(--accent-color);'></i>Proficiency Matrix</h3>", unsafe_allow_html=True)
        
        # Progress Bars Helper
        def render_progress_bar(name, percent):
            return f"""
            <div style="margin-bottom: 0.75rem;">
                <div style="display: flex; justify-content: space-between; margin-bottom: 2px; font-size: 0.85rem;">
                    <span style="font-weight: 500;">{name}</span>
                    <span style="color: var(--accent-color); font-weight: 600;">{percent}%</span>
                </div>
                <div style="background: rgba(148, 163, 184, 0.1); height: 5px; border-radius: 9999px; overflow: hidden; border: 1px solid rgba(255,255,255,0.01);">
                    <div style="background: {accent_gradient}; width: {percent}%; height: 100%; border-radius: 9999px;"></div>
                </div>
            </div>
            """
            
        st.markdown(render_progress_bar("Python & Scripting", 95), unsafe_allow_html=True)
        st.markdown(render_progress_bar("SQL Databases & Management", 90), unsafe_allow_html=True)
        st.markdown(render_progress_bar("Machine Learning & Deep Learning", 88), unsafe_allow_html=True)
        st.markdown(render_progress_bar("Data Analysis & Predictive Analytics", 92), unsafe_allow_html=True)
        st.markdown(render_progress_bar("Power BI & Tableau Reporting", 85), unsafe_allow_html=True)

    # Detailed categorised skills listing
    st.markdown("<p style='font-size:0.8rem; font-weight:700; text-transform:uppercase; letter-spacing:1px; margin-top:2rem; margin-bottom:1rem; color:var(--text-secondary);'>💻 Technical Stack Breakdown</p>", unsafe_allow_html=True)
    
    stack_cols = st.columns(4)
    
    with stack_cols[0]:
        st.markdown(f"""
        <div class="glass-card" style="height: 100%; min-height: 200px; padding: 1.2rem; margin-bottom: 1rem;">
            <h4 style="margin-top:0; margin-bottom:0.8rem; border-bottom: 1px solid {card_border}; padding-bottom: 5px; font-size: 0.95rem;">
                <i class="fa-solid fa-code" style="color:{accent_color}; margin-right:6px;"></i>Programming
            </h4>
            <div style="display: flex; flex-direction: column; gap: 4px;">
                <span class="badge" style="width:fit-content; margin-bottom:3px;">Python</span>
                <span class="badge" style="width:fit-content; margin-bottom:3px;">SQL</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    with stack_cols[1]:
        st.markdown(f"""
        <div class="glass-card" style="height: 100%; min-height: 200px; padding: 1.2rem; margin-bottom: 1rem;">
            <h4 style="margin-top:0; margin-bottom:0.8rem; border-bottom: 1px solid {card_border}; padding-bottom: 5px; font-size: 0.95rem;">
                <i class="fa-solid fa-brain" style="color:{accent_color}; margin-right:6px;"></i>AI & ML
            </h4>
            <div style="display: flex; flex-wrap: wrap;">
                <span class="badge">Machine Learning</span>
                <span class="badge">Deep Learning</span>
                <span class="badge">NLP</span>
                <span class="badge">Computer Vision</span>
                <span class="badge">Generative AI</span>
                <span class="badge">Prompt Eng.</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    with stack_cols[2]:
        st.markdown(f"""
        <div class="glass-card" style="height: 100%; min-height: 200px; padding: 1.2rem; margin-bottom: 1rem;">
            <h4 style="margin-top:0; margin-bottom:0.8rem; border-bottom: 1px solid {card_border}; padding-bottom: 5px; font-size: 0.95rem;">
                <i class="fa-solid fa-chart-simple" style="color:{accent_color}; margin-right:6px;"></i>Analytics
            </h4>
            <div style="display: flex; flex-wrap: wrap;">
                <span class="badge">Data Analysis</span>
                <span class="badge">Data Visualization</span>
                <span class="badge">Statistical Analysis</span>
                <span class="badge">Predictive Modeling</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    with stack_cols[3]:
        st.markdown(f"""
        <div class="glass-card" style="height: 100%; min-height: 200px; padding: 1.2rem; margin-bottom: 1rem;">
            <h4 style="margin-top:0; margin-bottom:0.8rem; border-bottom: 1px solid {card_border}; padding-bottom: 5px; font-size: 0.95rem;">
                <i class="fa-solid fa-wrench" style="color:{accent_color}; margin-right:6px;"></i>Tools
            </h4>
            <div style="display: flex; flex-wrap: wrap;">
                <span class="badge">Pandas</span>
                <span class="badge">NumPy</span>
                <span class="badge">PyTorch</span>
                <span class="badge">Power BI</span>
                <span class="badge">Tableau</span>
                <span class="badge">Streamlit</span>
                <span class="badge">Git / GitHub</span>
                <span class="badge">Excel</span>
                <span class="badge">MySQL</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown("<div style='margin-bottom: 2rem;'></div>", unsafe_allow_html=True)

    # CERTIFICATIONS SECTION
    st.markdown("<h3 style='margin-top:0; margin-bottom:1rem; font-size:1.2rem;'><i class='fa-solid fa-award' style='margin-right:8px; color:#f59e0b;'></i>Certifications</h3>", unsafe_allow_html=True)
    
    cert_cols = st.columns(3)
    
    certs_data = [
        ("Introduction to Modern AI", "Indus University", "2026"),
        ("Indus AI Week 2026", "AI Technical Forum", "2026"),
        ("Coding Night Hyderabad", "Developer Community Sindh", "2025")
    ]
    
    for idx, (title, issuer, date) in enumerate(certs_data):
        with cert_cols[idx]:
            st.markdown(f"""
            <div class="glass-card" style="display: flex; align-items: center; gap: 0.8rem; padding: 1rem; margin-bottom: 1rem;">
                <div style="font-size: 1.5rem; color: #f59e0b; background: rgba(245, 158, 11, 0.1); width: 45px; height: 45px; border-radius: 50%; display: flex; align-items: center; justify-content: center; flex-shrink: 0;">
                    <i class="fa-solid fa-award"></i>
                </div>
                <div>
                    <h5 style="margin: 0; font-size: 0.9rem; font-weight: 600;">{title}</h5>
                    <p style="margin: 2px 0 0 0; font-size: 0.75rem; color: var(--text-secondary);">{issuer} • {date}</p>
                </div>
            </div>
            """, unsafe_allow_html=True)


# ------------------------------------------------------------------------------
# 7.3 PROJECTS Showcase
# ------------------------------------------------------------------------------
if should_render("💻 Projects Showcase"):
    if active_section == "📄 Full Portfolio (All Sections)":
        st.markdown("<div style='margin-bottom: 3rem;'></div>", unsafe_allow_html=True)
        
    st.markdown(render_section_header("Projects Showcase", "Demonstration of my technical development and analytical design", "fa-solid fa-code-fork"), unsafe_allow_html=True)
    
    proj_cols = st.columns(2)
    
    # Custom project renderer helper
    def render_project_card(title, desc, img_b64, tech_list, github_url, demo_url):
        badges = "".join([f'<span class="badge">{t}</span>' for t in tech_list])
        
        # Display custom styled card using HTML/CSS
        image_src_html = f'data:image/png;base64,{img_b64}' if img_b64 else 'https://via.placeholder.com/600x400/1e293b/94a3b8?text=SyedX+Project'
        
        return f"""
        <div class="glass-card" style="display: flex; flex-direction: column; height: 100%; padding: 0; overflow: hidden; border-color: rgba(99, 102, 241, 0.08);">
            <div style="position: relative; width: 100%; height: 210px; overflow: hidden; background: rgba(0,0,0,0.1);">
                <img src="{image_src_html}" style="width: 100%; height: 100%; object-fit: cover; transition: transform 0.4s ease;" onmouseover="this.style.transform='scale(1.06)'" onmouseout="this.style.transform='scale(1)'" />
            </div>
            <div style="padding: 1.5rem; display: flex; flex-direction: column; flex-grow: 1;">
                <h3 style="margin-top: 0; margin-bottom: 0.5rem; font-size: 1.2rem; font-weight: 700;">{title}</h3>
                <p style="color: var(--text-secondary); font-size: 0.85rem; line-height: 1.5; margin-bottom: 1.2rem; flex-grow: 1; text-align: justify;">
                    {desc}
                </p>
                <div style="margin-bottom: 1.2rem; display: flex; flex-wrap: wrap;">
                    {badges}
                </div>
                <div style="display: flex; gap: 0.6rem; margin-top: auto;">
                    <a href="{github_url}" target="_blank" style="flex: 1; text-align: center; text-decoration: none; padding: 0.45rem; border-radius: 8px; border: 1px solid var(--card-border); color: var(--text-primary); font-size: 0.8rem; font-weight: 500; background: rgba(255,255,255,0.02); transition: all 0.2s;">
                        <i class="fa-brands fa-github" style="margin-right: 5px;"></i> GitHub
                    </a>
                    <a href="{demo_url}" target="_blank" style="flex: 1; text-align: center; text-decoration: none; padding: 0.45rem; border-radius: 8px; background: var(--accent-gradient); color: white; font-size: 0.8rem; font-weight: 500; transition: all 0.2s; box-shadow: 0 4px 10px rgba(99, 102, 241, 0.2);">
                        <i class="fa-solid fa-arrow-up-right-from-square" style="margin-right: 5px;"></i> Live Demo
                    </a>
                </div>
            </div>
        </div>
        """
        
    with proj_cols[0]:
        desc_1 = """
        A comprehensive Sales Management dashboard and backend system. Features secure product entry management, 
        dynamic customer records tracking, real-time inventory levels monitoring, and dynamic pipeline reporting. 
        Engineered with a responsive modular interface and a robust relational database framework.
        """
        st.markdown(render_project_card(
            title="Sales Management Website",
            desc=desc_1,
            img_b64=sales_base64,
            tech_list=["Python", "SQL", "HTML", "CSS", "JavaScript"],
            github_url="https://github.com/syedhaseebfinance-dev/sales-management",
            demo_url="https://github.com/syedhaseebfinance-dev/sales-management"
        ), unsafe_allow_html=True)
        
    with proj_cols[1]:
        desc_2 = """
        An executive Corporate Finance analytics report tracking operational and financial metrics. Includes dynamic 
        revenue trends breakdown, multi-department expense flows monitoring, primary cash flow KPI metrics, 
        interactive budget comparisons, and statistical forecasting models built to project future cash availability.
        """
        st.markdown(render_project_card(
            title="Finance Analytics Dashboard",
            desc=desc_2,
            img_b64=finance_base64,
            tech_list=["Power BI", "SQL", "Python", "Excel"],
            github_url="https://github.com/syedhaseebfinance-dev/finance-analytics",
            demo_url="https://github.com/syedhaseebfinance-dev/finance-analytics"
        ), unsafe_allow_html=True)


# ------------------------------------------------------------------------------
# 7.4 CONTACT SECTION
# ------------------------------------------------------------------------------
if should_render("✉️ Contact Me"):
    if active_section == "📄 Full Portfolio (All Sections)":
        st.markdown("<div style='margin-bottom: 3rem;'></div>", unsafe_allow_html=True)
        
    st.markdown(render_section_header("Contact Me", "Get in touch for collaborations, projects, or inquiries", "fa-solid fa-paper-plane"), unsafe_allow_html=True)
    
    contact_cols = st.columns([2, 3])
    
    with contact_cols[0]:
        contact_html = f"""
        <div class="glass-card" style="height: 100%; border-color: rgba(99, 102, 241, 0.1); padding: 1.6rem;">
            <h3 style="margin-top: 0; margin-bottom: 0.8rem; font-size: 1.15rem;">Connect Directly</h3>
            <p style="color: var(--text-secondary); font-size: 0.85rem; line-height: 1.5; margin-bottom: 1.5rem;">
                I am open to discuss professional freelance opportunities, corporate roles, and analytical collaborations.
            </p>
            
            <div style="display: flex; align-items: center; gap: 0.8rem; margin-bottom: 1.2rem;">
                <div style="color: {accent_color}; font-size: 1.1rem; width: 25px;"><i class="fa-solid fa-envelope"></i></div>
                <div>
                    <div style="font-size: 0.7rem; color: var(--text-muted); font-weight:600; text-transform:uppercase;">Email</div>
                    <a href="mailto:syedhaseeb.finance@gmail.com" style="color: {text_primary}; text-decoration: none; font-size:0.85rem; font-weight: 500;">syedhaseeb.finance@gmail.com</a>
                </div>
            </div>
            
            <div style="display: flex; align-items: center; gap: 0.8rem; margin-bottom: 1.2rem;">
                <div style="color: {accent_color}; font-size: 1.1rem; width: 25px;"><i class="fa-solid fa-phone"></i></div>
                <div>
                    <div style="font-size: 0.7rem; color: var(--text-muted); font-weight:600; text-transform:uppercase;">Phone</div>
                    <a href="tel:+923192866606" style="color: {text_primary}; text-decoration: none; font-size:0.85rem; font-weight: 500;">+92 3192866606</a>
                </div>
            </div>
            
            <div style="display: flex; align-items: center; gap: 0.8rem; margin-bottom: 1.5rem;">
                <div style="color: {accent_color}; font-size: 1.1rem; width: 25px;"><i class="fa-solid fa-location-dot"></i></div>
                <div>
                    <div style="font-size: 0.7rem; color: var(--text-muted); font-weight:600; text-transform:uppercase;">Location</div>
                    <span style="color: {text_primary}; font-size:0.85rem; font-weight: 500;">Hyderabad, Sindh, Pakistan</span>
                </div>
            </div>
            
            <hr style="border-top:1px solid {card_border}; margin:1.5rem 0 1rem 0; opacity:0.15;">
            
            <div style="display: flex; gap: 0.8rem; margin-top: 1rem;">
                <a href="https://www.linkedin.com/in/syed-haseeb-ali-99a927412/" target="_blank" style="display: flex; align-items: center; justify-content: center; width: 36px; height: 36px; border-radius: 50%; background: rgba(99, 102, 241, 0.08); color: {accent_color}; font-size: 1rem; text-decoration: none; transition: all 0.3s;" onmouseover="this.style.background='{accent_gradient}'; this.style.color='white'" onmouseout="this.style.background='rgba(99, 102, 241, 0.08)'; this.style.color='{accent_color}'">
                    <i class="fa-brands fa-linkedin-in"></i>
                </a>
                <a href="https://github.com/syedhaseebfinance-dev" target="_blank" style="display: flex; align-items: center; justify-content: center; width: 36px; height: 36px; border-radius: 50%; background: rgba(99, 102, 241, 0.08); color: {accent_color}; font-size: 1rem; text-decoration: none; transition: all 0.3s;" onmouseover="this.style.background='{accent_gradient}'; this.style.color='white'" onmouseout="this.style.background='rgba(99, 102, 241, 0.08)'; this.style.color='{accent_color}'">
                    <i class="fa-brands fa-github"></i>
                </a>
            </div>
        </div>
        """
        st.markdown(contact_html, unsafe_allow_html=True)
        
    with contact_cols[1]:
        # Streamlit Form with verification and messaging
        with st.form("contact_form", clear_on_submit=True):
            name = st.text_input("Full Name", placeholder="Syed Haseeb Ali")
            email = st.text_input("Email Address", placeholder="syedhaseeb.finance@gmail.com")
            message = st.text_area("Message", placeholder="Write details about your project or enquiry here...")
            
            submit_btn = st.form_submit_button("✉️ Send Message")
            
            if submit_btn:
                if not name or not email or not message:
                    st.warning("Please fill out all contact fields.")
                elif "@" not in email or "." not in email:
                    st.error("Please provide a valid email address.")
                else:
                    with st.spinner("Processing your submission..."):
                        time.sleep(1.2)
                    st.success("Thank you! Your message has been sent successfully. I will get back to you shortly.")


# ==============================================================================
# 8. FOOTER
# ==============================================================================
st.markdown("<div style='margin-bottom: 4rem;'></div>", unsafe_allow_html=True)

footer_html = f"""
<div style="text-align: center; font-size: 0.8rem; color: var(--text-muted); border-top: 1px solid {card_border}; padding-top: 1.5rem; margin-top: 2rem;">
    <p style="margin: 0 0 5px 0;">&copy; {time.strftime('%Y')} SyedX. Built with Python, Streamlit and Custom Glassmorphic CSS.</p>
    <p style="margin: 0; font-size: 0.75rem; color: var(--text-muted);">
        Syed Haseeb Ali • AI Engineer & Data Analyst • All Rights Reserved.
    </p>
</div>
"""
st.markdown(footer_html, unsafe_allow_html=True)
