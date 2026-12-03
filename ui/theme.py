"""Tema, ikon Lucide (SVG inline), dan komponen UI yang dipakai ulang oleh semua halaman."""
import html
import inspect

import streamlit as st

from .guide_content import GUIDES

ACCENT = "#F5A524"
COLORWAY = ["#F5A524", "#38BDF8", "#34D399", "#F472B6", "#A78BFA"]

# Ikon Lucide (ISC License), 24x24, stroke.
_ICONS = {
    "dumbbell": '<path d="M14.4 14.4 9.6 9.6"/><path d="M18.657 21.485a2 2 0 1 1-2.829-2.828l-1.767 1.768a2 2 0 1 1-2.829-2.829l6.364-6.364a2 2 0 1 1 2.829 2.829l-1.768 1.767a2 2 0 1 1 2.828 2.829z"/><path d="m21.5 21.5-1.4-1.4"/><path d="M3.9 3.9 2.5 2.5"/><path d="M6.404 12.768a2 2 0 1 1-2.829-2.829l1.768-1.767a2 2 0 1 1-2.828-2.829l2.828-2.828a2 2 0 1 1 2.829 2.828l1.767-1.768a2 2 0 1 1 2.829 2.829z"/>',
    "layout-dashboard": '<rect width="7" height="9" x="3" y="3" rx="1"/><rect width="7" height="5" x="14" y="3" rx="1"/><rect width="7" height="9" x="14" y="12" rx="1"/><rect width="7" height="5" x="3" y="16" rx="1"/>',
    "credit-card": '<rect width="20" height="14" x="2" y="5" rx="2"/><line x1="2" x2="22" y1="10" y2="10"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "scan-line": '<path d="M3 7V5a2 2 0 0 1 2-2h2"/><path d="M17 3h2a2 2 0 0 1 2 2v2"/><path d="M21 17v2a2 2 0 0 1-2 2h-2"/><path d="M7 21H5a2 2 0 0 1-2-2v-2"/><path d="M7 12h10"/>',
    "shield-alert": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="M12 8v4"/><path d="M12 16h.01"/>',
    "database": '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5V19A9 3 0 0 0 21 19V5"/><path d="M3 12A9 3 0 0 0 21 12"/>',
    "package": '<path d="m7.5 4.27 9 5.15"/><path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5"/><path d="M12 22V12"/>',
    "qr-code": '<rect width="5" height="5" x="3" y="3" rx="1"/><rect width="5" height="5" x="16" y="3" rx="1"/><rect width="5" height="5" x="3" y="16" rx="1"/><path d="M21 16h-3a2 2 0 0 0-2 2v3"/><path d="M21 21v.01"/><path d="M12 7v3a2 2 0 0 1-2 2H7"/><path d="M3 12h.01"/><path d="M12 3h.01"/><path d="M12 16v.01"/><path d="M16 12h1"/><path d="M21 12v.01"/><path d="M12 21v-1"/>',
    "bell": '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/>',
    "log-in": '<path d="M15 3h4a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-4"/><polyline points="10 17 15 12 10 7"/><line x1="15" x2="3" y1="12" y2="12"/>',
    "wallet": '<path d="M19 7V4a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1"/><path d="M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4"/>',
    "calendar": '<path d="M8 2v4"/><path d="M16 2v4"/><rect width="18" height="18" x="3" y="4" rx="2"/><path d="M3 10h18"/>',
    "activity": '<path d="M22 12h-2.48a2 2 0 0 0-1.93 1.46l-2.35 8.36a.25.25 0 0 1-.48 0L9.24 2.18a.25.25 0 0 0-.48 0l-2.35 8.36A2 2 0 0 1 4.49 12H2"/>',
    "info": '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/>',
}

def icon(name, size=18, color="currentColor"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" '
            f'style="flex:none;vertical-align:middle">{_ICONS.get(name, _ICONS["info"])}</svg>')

def esc(x):
    return html.escape(str(x))

def rp(x):
    return f"Rp {int(x):,}".replace(",", ".")

def md(s):
    """Render HTML satu baris/tanpa indentasi (indentasi 4 spasi akan dibaca Markdown sebagai blok kode)."""
    st.markdown("".join(line.strip() for line in s.splitlines()), unsafe_allow_html=True)

def fit(fn):
    """Argumen lebar penuh yang cocok untuk versi Streamlit terpasang (use_container_width dihapus di versi baru)."""
    try:
        return {"use_container_width": True} if "use_container_width" in inspect.signature(fn).parameters else {"width": "stretch"}
    except (TypeError, ValueError):
        return {}

def table(df, **kw):
    st.dataframe(df, hide_index=True, **fit(st.dataframe), **kw)

def chart(fig, key):
    """Plotly dengan gaya konsisten."""
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                      colorway=COLORWAY, margin=dict(l=8, r=8, t=40, b=8),
                      font=dict(family="Inter, system-ui, sans-serif", size=13))
    st.plotly_chart(fig, key=key, **fit(st.plotly_chart))

_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
html, body, [class*="st-"], .stApp { font-family: 'Inter', system-ui, -apple-system, 'Segoe UI', sans-serif; }
html, body, [class*="st-"], .stApp { font-family: 'Inter', system-ui, -apple-system, 'Segoe UI', sans-serif; }
[data-testid="stIconMaterial"], [class*="material-symbols"] { font-family: 'Material Symbols Rounded' !important; }
#MainMenu, footer { visibility: hidden; }
header[data-testid="stHeader"] { background: transparent; }
.block-container { padding-top: 2.2rem; padding-bottom: 3rem; max-width: 1240px; }
[data-testid="stSidebar"] { background: #0F131B; border-right: 1px solid #1E2430; }
[data-testid="stSidebar"] .block-container { padding-top: 1.2rem; }
.mg-card { background:#141922; border:1px solid #232A38; border-radius:14px; padding:16px 18px; }
.mg-brand { display:flex; align-items:center; gap:10px; margin-bottom:2px; }
.mg-logo { width:38px; height:38px; border-radius:10px; background:#F5A524; color:#111; display:flex; align-items:center; justify-content:center; flex:none; }
.mg-brand b { font-size:1.05rem; letter-spacing:.2px; } .mg-brand small { color:#8B94A5; display:block; font-size:.72rem; margin-top:-2px; }
.mg-user { display:flex; align-items:center; gap:10px; background:#141922; border:1px solid #232A38; border-radius:12px; padding:10px 12px; margin:14px 0 10px; }
.mg-avatar { width:34px; height:34px; border-radius:50%; background:#232A38; color:#F5A524; display:flex; align-items:center; justify-content:center; font-weight:700; flex:none; }
.mg-user div { min-width:0; } .mg-user b { display:block; font-size:.9rem; overflow:hidden; text-overflow:ellipsis; white-space:nowrap; }
.mg-badge { display:inline-block; padding:2px 10px; border-radius:999px; font-size:.72rem; font-weight:600; }
.mg-badge.admin { background:rgba(245,165,36,.16); color:#F5A524; } .mg-badge.member { background:rgba(56,189,248,.16); color:#38BDF8; }
.mg-badge.ok { background:rgba(52,211,153,.16); color:#34D399; } .mg-badge.warn { background:rgba(245,165,36,.16); color:#F5A524; }
.mg-badge.bad { background:rgba(248,113,113,.16); color:#F87171; } .mg-badge.muted { background:#232A38; color:#9AA3B2; }
.mg-navlabel { color:#7C8596; font-size:.68rem; font-weight:600; letter-spacing:1.2px; margin:14px 0 4px 4px; }
.mg-head { display:flex; align-items:center; gap:14px; margin-bottom:4px; }
.mg-head .mg-hicon { width:44px; height:44px; border-radius:12px; background:rgba(245,165,36,.14); color:#F5A524; display:flex; align-items:center; justify-content:center; flex:none; }
.mg-head h1 { font-size:1.65rem; line-height:1.2; margin:0; padding:0; } .mg-head p { margin:2px 0 0; color:#8B94A5; font-size:.92rem; }
.mg-kpi { display:flex; align-items:flex-start; gap:14px; height:100%; }
.mg-kpi .mg-kicon { width:38px; height:38px; border-radius:10px; background:rgba(245,165,36,.14); color:#F5A524; display:flex; align-items:center; justify-content:center; flex:none; }
.mg-kpi small { color:#8B94A5; font-size:.78rem; display:block; } .mg-kpi b { font-size:1.55rem; line-height:1.25; display:block; word-break:break-word; }
.mg-kpi span { color:#7C8596; font-size:.74rem; }
.mg-section { margin:18px 0 6px; } .mg-section h3 { margin:0; font-size:1.1rem; } .mg-section p { margin:2px 0 0; color:#8B94A5; font-size:.88rem; }
.mg-empty { text-align:center; padding:28px 18px; border:1px dashed #2C3547; border-radius:14px; color:#9AA3B2; }
.mg-empty b { display:block; color:#E8EAED; margin-bottom:4px; }
.mg-banner { border-left:4px solid #F5A524; background:rgba(245,165,36,.08); border-radius:10px; padding:10px 14px; margin:8px 0 14px; font-size:.9rem; }
.mg-banner b { color:#F5A524; }
.mg-result { border-radius:14px; padding:20px 22px; margin:10px 0; border:1px solid; }
.mg-result.ok { background:rgba(52,211,153,.10); border-color:#34D399; } .mg-result.bad { background:rgba(248,113,113,.10); border-color:#F87171; }
.mg-result b { font-size:1.25rem; display:block; } .mg-result span { color:#9AA3B2; font-size:.8rem; }
.mg-price b { font-size:1.2rem; display:block; margin:4px 0; } .mg-price small { color:#8B94A5; }
.mg-notif { border-left:3px solid #F5A524; } .mg-notif small { color:#7C8596; display:block; margin-bottom:2px; }
.mg-hero { background:linear-gradient(160deg,#171D29 0%,#0F131B 100%); border:1px solid #232A38; border-radius:18px; padding:34px 30px; height:100%; }
.mg-hero h1 { font-size:2.1rem; line-height:1.2; margin:18px 0 10px; } .mg-hero p { color:#9AA3B2; }
.mg-hero ul { list-style:none; padding:0; margin:18px 0; } .mg-hero li { display:flex; gap:10px; align-items:flex-start; color:#C9CFDA; margin:10px 0; font-size:.92rem; }
.mg-hero li svg { color:#F5A524; margin-top:2px; }
/* tombol utama: teks gelap agar kontras di atas aksen kuning */
button[kind="primary"], [data-testid="stBaseButton-primary"], [data-testid="stBaseButton-primaryFormSubmit"] { color:#111 !important; font-weight:600; }
button[kind="primary"] p, [data-testid="stBaseButton-primary"] p, [data-testid="stBaseButton-primaryFormSubmit"] p { color:#111 !important; }
[data-testid="stSidebar"] button { justify-content:flex-start; border-radius:10px; }
@media (max-width: 760px) {
  .block-container { padding-left:1rem; padding-right:1rem; padding-top:1.4rem; }
  .mg-head h1 { font-size:1.35rem; } .mg-hero { padding:22px 18px; } .mg-hero h1 { font-size:1.6rem; } .mg-kpi b { font-size:1.3rem; }
}
"""

def inject_css():
    st.markdown(f"<style>{_CSS}</style>", unsafe_allow_html=True)

def hide_sidebar():
    st.markdown("<style>[data-testid='stSidebar'],[data-testid='stSidebarCollapsedControl'],"
                "[data-testid='collapsedControl']{display:none}</style>", unsafe_allow_html=True)

def brand_block():
    md(f'<div class="mg-brand"><div class="mg-logo">{icon("dumbbell", 22)}</div>'
       '<div><b>Malibu Gym V2</b><small>Digital Gym Management</small></div></div>')

def user_block(name, role):
    label = "Admin" if role == "admin" else "Member"
    md(f'<div class="mg-user"><div class="mg-avatar">{esc((name or "?")[:1].upper())}</div>'
       f'<div><b>{esc(name)}</b><span class="mg-badge {role}">{label}</span></div></div>')

def nav_label(text):
    md(f'<div class="mg-navlabel">{esc(text.upper())}</div>')

def badge(text, tone="muted"):
    return f'<span class="mg-badge {tone}">{esc(text)}</span>'

def render_guide(key):
    """Isi panduan penggunaan untuk satu halaman (format seragam)."""
    g = GUIDES[key]
    st.markdown(f"**Fungsi halaman**\n\n{g['purpose']}")
    st.markdown("**Langkah penggunaan**\n\n" + "\n".join(f"{i}. {s}" for i, s in enumerate(g["steps"], 1)))
    for head, text in g["details"]:
        st.markdown(f"**{head}**\n\n{text}")
    for n in g["notes"]:
        st.info(n)

def guide_button(key):
    with st.popover("Panduan Penggunaan", icon=":material/info:", **fit(st.popover)):
        st.markdown(f"##### Panduan: {key}")
        render_guide(key)

def page_header(title, subtitle, guide_key, lucide):
    """Judul halaman + tombol Panduan Penggunaan di kanan (wajib di semua halaman)."""
    left, right = st.columns([5, 1.4], vertical_alignment="center")
    with left:
        md(f'<div class="mg-head"><div class="mg-hicon">{icon(lucide, 22)}</div>'
           f'<div><h1>{esc(title)}</h1><p>{esc(subtitle)}</p></div></div>')
    with right:
        guide_button(guide_key)
    st.write("")

def section(title, caption=""):
    md(f'<div class="mg-section"><h3>{esc(title)}</h3>' + (f"<p>{esc(caption)}</p>" if caption else "") + "</div>")

def kpi_row(items):
    """items: [(label, value, hint, lucide_icon)]"""
    for col, (label, value, hint, ic) in zip(st.columns(len(items)), items):
        with col:
            md(f'<div class="mg-card mg-kpi"><div class="mg-kicon">{icon(ic, 20)}</div><div><small>{esc(label)}</small>'
               f'<b>{esc(value)}</b><span>{esc(hint)}</span></div></div>')

def empty_state(title, text):
    md(f'<div class="mg-empty"><b>{esc(title)}</b>{esc(text)}</div>')

def banner(title, text):
    md(f'<div class="mg-banner"><b>{esc(title)}.</b> {esc(text)}</div>')
