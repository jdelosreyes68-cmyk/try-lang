import streamlit as st

def apply_theme():
    st.markdown("""
    <style>
    .stApp { background:#F5F8F1; color:#1F2937; }
    [data-testid="stSidebar"] {
      background:linear-gradient(180deg,#E2F0E5 0%,#F4F7ED 100%);
      border-right:1px solid #D3E3D5;
    }
    .block-container {padding-top:1.35rem;padding-bottom:2rem;max-width:1550px;}
    .hero {
      background:linear-gradient(115deg,#123B2D 0%,#176B4D 58%,#0F766E 100%);
      color:white;padding:1.5rem 1.7rem;border-radius:18px;margin-bottom:1rem;
    }
    .hero p {color:#E5F3E9;margin-bottom:0;}
    .kpi {
      background:white;border:1px solid #DDE8DC;border-radius:14px;
      padding:1rem 1.1rem;min-height:112px;box-shadow:0 2px 9px rgba(24,60,42,.045);
    }
    .kpi-label {color:#66756B;font-size:.82rem;margin-bottom:.35rem;}
    .kpi-value {color:#176B4D;font-size:1.8rem;font-weight:750;line-height:1.15;}
    .kpi-note {color:#778279;font-size:.76rem;margin-top:.35rem;}
    .note {background:#EAF3E9;border-left:4px solid #238B57;padding:.8rem 1rem;
      border-radius:8px;color:#284B38;margin:.5rem 0 1rem;}
    div[data-testid="stMetric"] {background:white;border:1px solid #DDE8DC;
      padding:13px 15px;border-radius:12px;}
    </style>
    """, unsafe_allow_html=True)

def hero(title, subtitle):
    st.markdown(f'<div class="hero"><h1 style="margin:0 0 .35rem 0;">{title}</h1>'
                f'<p>{subtitle}</p></div>', unsafe_allow_html=True)

def kpi(label, value, note=""):
    st.markdown(f'<div class="kpi"><div class="kpi-label">{label}</div>'
                f'<div class="kpi-value">{value}</div><div class="kpi-note">{note}</div></div>',
                unsafe_allow_html=True)

def polish(fig, height=350):
    fig.update_layout(height=height, paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)", font=dict(color="#26382E"),
        margin=dict(l=10,r=10,t=50,b=10), legend_title_text="")
    fig.update_xaxes(showgrid=False, linecolor="#DCE6DC")
    fig.update_yaxes(gridcolor="#E8EEE7", zeroline=False)
    return fig
