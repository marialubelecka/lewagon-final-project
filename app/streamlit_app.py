"""Présentation : « Métier vs IA »

- Vue présentatrice (URL de l'app) : les étapes de la présentation, à projeter.
- Vue jury (URL de l'app + ?vote=1, via le QR code) : le vote sur téléphone.
Les votes sont gardés en mémoire tant que l'application tourne.
"""
import io
import threading
from collections import Counter
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import segno
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Métier vs IA", page_icon="🤖",
                   layout="wide", initial_sidebar_state="collapsed")

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
ASSETS = Path(__file__).resolve().parent / "assets"
LOOKER = "https://datastudio.google.com/embed/reporting/15d119c3-3b04-4cd0-892a-6e436af2c028/page/"
PAGES = {"contexte": "p_20qjczev9d", "simulateur": "p_gpvb17hw9d", "metiers": "p_inxqsnhv9d", "solutions": "p_jnfwhwjw9d"}
try:
    APP_URL = st.secrets.get("APP_URL", "")
except Exception:
    APP_URL = ""

INK, SOFT, TEAL, CLARET, PALE, BG = "#1A1817", "#5B4F4B", "#0D7680", "#990F3D", "#F4D5CC", "#FFFAF7"
CHOIX = ["Développeur", "Vendeur junior", "Réceptionniste", "Aucun des trois"]
BONNE = "Réceptionniste"

# ---------- style ----------
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Libre+Franklin:wght@400;600;800&display=swap');
html, body, [class*="st-"], .stMarkdown {{ font-family: 'Libre Franklin', Arial, sans-serif; }}
.stApp {{ background: {BG}; }}
#MainMenu, header, footer {{ visibility: hidden; }}
.block-container {{ padding-top: 1.6rem; padding-bottom: 1rem; max-width: 1400px; }}
.act {{ color: {CLARET}; font-weight: 800; font-size: 15px; letter-spacing: .02em; margin-bottom: 4px; }}
.h1 {{ font-size: clamp(34px, 4.6vw, 64px); font-weight: 800; line-height: 1.04; letter-spacing: -.02em; color: {INK}; margin: 0 0 12px; }}
.h2 {{ font-size: clamp(26px, 3vw, 42px); font-weight: 800; line-height: 1.08; letter-spacing: -.02em; color: {INK}; margin: 0 0 10px; }}
.lede {{ font-size: 20px; color: {SOFT}; margin: 0 0 18px; }}
.big {{ font-size: clamp(48px, 7vw, 104px); font-weight: 800; line-height: 1; letter-spacing: -.03em; }}
.card {{ background: #fff; border: 1px solid #EBDCD5; border-radius: 18px; padding: 22px 24px; height: 100%; }}
.card h3 {{ font-size: 22px; font-weight: 800; margin: 6px 0 8px; color: {INK}; }}
.card p {{ font-size: 16px; color: {SOFT}; margin: 0; line-height: 1.45; }}
.pill {{ display: inline-block; font-size: 13px; font-weight: 800; padding: 4px 12px; border-radius: 20px; }}
.ok {{ background: #D3ECEE; color: {TEAL}; }} .warn {{ background: #F6D3DC; color: {CLARET}; }}
.note {{ background: #FFE3DC; border-radius: 14px; padding: 14px 20px; font-size: 18px; color: {INK}; }}
.src {{ font-size: 13px; color: {SOFT}; margin-top: 8px; }}
.live {{ color: {TEAL}; font-weight: 800; font-size: 14px; }}
.live:before {{ content: ""; display: inline-block; width: 10px; height: 10px; border-radius: 50%; background: {CLARET}; margin-right: 8px; animation: p 1.6s infinite; }}
@keyframes p {{ 50% {{ opacity: .25; }} }}
.neutral {{ background: #EFE4DF; color: {INK}; }}
.quiz {{ background: #fff; border: 2px solid {CLARET}; border-radius: 22px; padding: 26px 30px; }}
.quiz .q {{ font-size: clamp(26px, 2.6vw, 38px); font-weight: 800; line-height: 1.15; color: {INK}; margin: 6px 0 18px; }}
.quiz .opts {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }}
.quiz .opt {{ background: {BG}; border: 1px solid #EBDCD5; border-radius: 12px; padding: 10px 14px; font-size: 18px; font-weight: 600; color: {INK}; }}
.reco {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin-top: 8px; }}
.rc {{ background: #fff; border: 1px solid #EBDCD5; border-radius: 20px; padding: 24px 26px; display: flex; flex-direction: column; border-top: 6px solid var(--c); }}
.rc .top {{ display: flex; justify-content: space-between; align-items: center; min-height: 30px; }}
.rc .job {{ font-size: 15px; font-weight: 800; color: {SOFT}; text-transform: uppercase; letter-spacing: .06em; }}
.rc .verb {{ font-size: clamp(24px, 2.2vw, 32px); font-weight: 800; line-height: 1.1; color: {INK}; margin: 18px 0 10px; min-height: 2.2em; }}
.rc .txt {{ font-size: 17px; color: {SOFT}; line-height: 1.45; flex: 1; margin: 0; }}
.rc .kpi {{ border-top: 1px solid #EFE4DF; margin-top: 18px; padding-top: 14px; }}
.rc .kpi b {{ display: block; font-size: 34px; font-weight: 800; color: var(--c); letter-spacing: -.02em; line-height: 1.1; }}
.rc .kpi span {{ font-size: 14px; color: {SOFT}; }}
.steps {{ display: grid; grid-template-columns: auto repeat(3, 1fr); gap: 20px; align-items: center; margin-top: 22px; background: #FFE3DC; border-radius: 16px; padding: 16px 24px; }}
.steps .lab {{ font-weight: 800; font-size: 16px; color: {INK}; }}
.steps .st {{ font-size: 17px; color: {INK}; }}
.steps .st i {{ font-style: normal; font-weight: 800; color: {CLARET}; margin-right: 8px; }}
.amber {{ background: #FCE9D2; color: #A85A0B; }}
.grid2 {{ display: grid; grid-template-columns: 1.65fr 1fr; gap: 20px; margin-top: 22px; }}
.box {{ background: #fff; border: 1px solid #EBDCD5; border-radius: 20px; padding: 22px 26px; }}
.eyebrow {{ font-size: 13px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; color: {SOFT}; }}
.box h3 {{ font-size: 24px; font-weight: 800; color: {INK}; margin: 4px 0 14px; }}
.dt {{ width: 100%; border-collapse: collapse; }}
.dt th {{ text-align: left; font-size: 12px; font-weight: 800; letter-spacing: .08em; color: {SOFT}; padding: 0 10px 8px 0; border-bottom: 2px solid {INK}; }}
.dt td {{ font-size: 16px; color: {INK}; padding: 14px 10px 14px 0; border-bottom: 1px solid #EFE4DF; vertical-align: middle; }}
.dt tr:last-child td {{ border-bottom: 0; }}
.dt, .dt tr, .dt th, .dt td {{ border-left: 0 !important; border-right: 0 !important; border-top: 0 !important; background: transparent !important; }}
.dt th {{ border-bottom: 2px solid {INK} !important; }}
.dt td {{ border-bottom: 1px solid #EFE4DF !important; }}
.dt tr:last-child td {{ border-bottom: 0 !important; }}
.dt td.ex {{ color: {SOFT}; font-size: 15px; }}
.dt .pill {{ letter-spacing: .06em; }}
.stp {{ display: flex; gap: 14px; margin-bottom: 16px; }}
.stp .n {{ flex: none; width: 32px; height: 32px; border-radius: 50%; background: {INK}; color: #fff; font-weight: 800; display: flex; align-items: center; justify-content: center; }}
.stp b {{ display: block; font-size: 17px; color: {INK}; }}
.stp span {{ font-size: 15px; color: {SOFT}; }}
.retenir {{ display: flex; gap: 22px; align-items: center; background: {INK}; color: #fff; border-radius: 16px; padding: 18px 26px; margin-top: 20px; font-size: 19px; }}
.retenir i {{ font-style: normal; flex: none; font-size: 13px; font-weight: 800; letter-spacing: .1em; color: #F2A65A; }}
.stButton button {{ border-radius: 24px; border: 1.5px solid {INK}; font-weight: 600; min-height: 44px; }}
.stButton button:hover {{ background: {INK}; color: {BG}; border-color: {INK}; }}
.srcs {{ display: flex; flex-wrap: wrap; gap: 10px; margin: 4px 0 6px; }}
.srcs span {{ background: #fff; border: 1px solid #EBDCD5; border-radius: 20px; padding: 6px 14px; font-size: 16px; color: {SOFT}; }}
.srcs b {{ color: {INK}; }}
.bar {{ margin: 14px 0 6px; }}
.bar span {{ font-size: 15px; color: {SOFT}; }}
.bar div {{ display: flex; align-items: center; gap: 10px; margin-top: 6px; }}
.bar i {{ display: block; height: 26px; border-radius: 6px; }}
.bar b {{ font-size: 28px; font-weight: 800; color: {INK}; }}
.punch {{ font-size: 24px; font-weight: 800; line-height: 1.2; color: {INK}; margin: 22px 0 0; }}
.flip {{ perspective: 1200px; height: 400px; cursor: pointer; }}
.flip-in {{ position: relative; width: 100%; height: 100%; transition: transform .8s cubic-bezier(.2,.7,.2,1); transform-style: preserve-3d; }}
.flip:hover .flip-in {{ transform: rotateY(180deg); }}
.face {{ position: absolute; inset: 0; backface-visibility: hidden; -webkit-backface-visibility: hidden; border-radius: 20px; padding: 26px 28px; border: 1px solid #EBDCD5; }}
.front {{ background: {CLARET}; color: #fff; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; }}
.front .emo {{ font-size: 96px; line-height: 1; animation: bob 2.2s ease-in-out infinite; }}
.front h3 {{ font-size: 28px; font-weight: 800; margin: 18px 0 8px; color: #fff; }}
.front p {{ font-size: 17px; opacity: .9; margin: 0 0 18px; }}
.front .hint {{ font-size: 14px; font-weight: 800; letter-spacing: .06em; background: rgba(255,255,255,.18); padding: 6px 14px; border-radius: 20px; }}
@keyframes bob {{ 50% {{ transform: translateY(-8px) rotate(-4deg); }} }}
.back {{ background: #fff; transform: rotateY(180deg); display: flex; flex-direction: column; justify-content: center; }}
.back .bar i {{ width: 0; transition: width 1s ease .6s; }}
.flip:hover .back .bar i {{ width: var(--w); }}
</style>""", unsafe_allow_html=True)


def html(s):
    st.markdown(s, unsafe_allow_html=True)


# ---------- données ----------
@st.cache_data
def load():
    res = pd.read_csv(DATA / "resultats.csv")
    sc = pd.read_csv(DATA / "cout_ia_scenarios.csv")
    base = pd.read_csv(DATA / "base_metiers.csv")
    m = pd.read_csv(DATA / "metiers_700.csv")
    return res, sc, base, m


RES, SC, BASE, M = load()


# ---------- votes partagés entre tous les téléphones ----------
@st.cache_resource
def urne():
    return {"votes": Counter(), "lock": threading.Lock()}


U = urne()


def total_votes():
    return sum(U["votes"].values())


# ---------- vue jury : vote sur téléphone ----------
if st.query_params.get("vote") == "1":
    html('<div class="act">Métier vs IA</div>')
    html('<div class="h2">3 métiers, 3 verdicts : lequel l’IA peut-elle vraiment remplacer de façon rentable ?</div>')
    html('<p class="lede">Rentable dans tous les scénarios, même le pire.</p>')
    if st.session_state.get("a_vote") or st.query_params.get("v") == "1":
        html('<div class="note"><b>Merci, votre vote est enregistré.</b><br>Réponse à la fin de la présentation.</div>')
    else:
        choix = st.radio("Votre réponse", CHOIX, index=None, label_visibility="collapsed")
        if st.button("Voter", type="primary", use_container_width=True, disabled=choix is None):
            with U["lock"]:
                U["votes"][choix] += 1
            st.session_state.a_vote = True
            st.query_params["v"] = "1"
            st.rerun()
    st.stop()


# ---------- vue présentatrice ----------
def looker(page, height=640):
    html('<span class="live">En direct depuis notre dashboard Looker Studio</span>')
    components.iframe(LOOKER + PAGES[page], height=height, scrolling=False)


def qr_png(url):
    buf = io.BytesIO()
    segno.make(url, error="m").save(buf, kind="png", scale=12, border=2, dark=INK, light="#FFFFFF")
    return buf.getvalue()


def plot_style(fig, h=430):
    fig.update_layout(height=h, margin=dict(l=10, r=30, t=30, b=10), paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)", font=dict(family="Libre Franklin, Arial", size=15, color=SOFT),
                      legend=dict(orientation="h", y=1.12, x=0), barmode="stack")
    fig.update_xaxes(showgrid=False, zeroline=False)
    fig.update_yaxes(showgrid=False)
    return fig


def s_ouverture():
    c1, c2 = st.columns([1.35, 1], gap="large")
    with c1:
        html('<div class="act">Clarisse · Elise · Maria · Océane</div>')
        html('<div class="h1">Métier vs IA</div>')
        html('<div class="quiz"><span class="pill warn">Quiz · à vous de parier</span>'
             '<div class="q">3 métiers : lequel l’IA peut-elle vraiment remplacer de façon rentable ?</div>'
             '<div class="opts"><div class="opt">Développeur</div><div class="opt">Vendeur junior</div>'
             '<div class="opt">Réceptionniste</div><div class="opt">Aucun des trois</div></div></div>')
        html('<p class="src">Scannez le QR code pour voter · réponse à la fin de la présentation.</p>')
    with c2:
        url = st.session_state.get("app_url") or APP_URL
        if not url:
            try:
                host = st.context.headers.get("Host", "")
                if host:
                    url = ("http://" if host.startswith(("localhost", "127.")) else "https://") + host
            except Exception:
                url = ""
        if url:
            st.image(qr_png(url.rstrip("/") + "/?vote=1"), width=320)
            html(f'<p class="src">Scannez pour voter · {url.rstrip("/")}/?vote=1</p>')
        else:
            st.info("Ajoutez l’adresse de l’application (menu ‹ en haut à gauche) pour afficher le QR code.")

        @st.fragment(run_every=3)
        def compteur():
            n = total_votes()
            html(f'<div class="big" style="color:{TEAL};font-size:56px">{n}</div><p class="lede">vote{"s" if n > 1 else ""} reçu{"s" if n > 1 else ""}</p>')
        compteur()


def s_probleme():
    html('<div class="act">Le problème</div>')
    html('<div class="h1">Sur le papier, l’IA est neuf fois moins chère</div>')
    c1, c2 = st.columns(2, gap="large")
    with c1:
        html(f'<div class="card"><div class="big" style="color:{CLARET}">54 354 $</div><p style="font-size:20px">par an pour une réceptionniste, charges comprises</p></div>')
    with c2:
        html(f'<div class="card"><div class="big" style="color:{TEAL}">6 000 $</div><p style="font-size:20px">par an pour une réceptionniste IA haut de gamme</p></div>')
    html('<p style="font-size:26px;margin-top:22px"><b>Mais qui vérifie son travail ? Est-il aussi bon ? Remplace-t-elle vraiment le poste ?</b></p>')
    html('<p class="src">Salaires BLS OEWS mai 2025 + 43 % de charges (BLS ECEC) · prix publics vérifiés le 30/11/2026</p>')


def s_question():
    html('<div class="act">Notre question</div>')
    html('<div class="h2">Pour une entreprise, l’IA est-elle rentable pour remplacer ou assister un salarié, une fois comptés son coût réel et la qualité de son travail ?</div>')
    c1, c2, c3 = st.columns(3, gap="medium")
    for col, (m, tag, cls, txt) in zip([c1, c2, c3], [
        ("Réceptionniste", "Remplacer", "warn", "Très répétitif : on la disait la première menacée."),
        ("Vendeur junior", "Remplacer", "warn", "Au contact des clients : l’IA peut répondre seule aux questions simples."),
        ("Développeur", "Assister", "ok", "Qualifié et bien payé : l’IA lui fait gagner du temps.")]):
        with col:
            html(f'<div class="card"><span class="pill {cls}">{tag}</span><h3>{m}</h3><p>{txt}</p></div>')
    html('<div class="note" style="margin-top:20px"><b>Gain annuel</b> = ce que l’IA fait gagner (part du poste × qualité × coût humain) − ce qu’elle coûte vraiment (licence + supervision humaine)</div>')


def s_donnees():
    html('<div class="act">Annexe · Les données et la méthode</div>')
    html('<div class="h2">Trois sources officielles, un pipeline versionné de bout en bout</div>')
    st.image(str(ASSETS / "pipeline.png"), use_container_width=True)


def s_contexte():
    html('<div class="act">1 · Le contexte</div>')
    looker("contexte", 780)


def s_nuage():
    html('<div class="act">1 · Le contexte</div>')
    html('<div class="h2">Si 2013 avait vu juste, tous les métiers seraient sur la diagonale</div>')
    html('<div class="srcs"><span>💼 Salaires <b>BLS 2025</b></span><span>🔮 Risque prédit <b>Oxford 2013</b></span>'
         '<span>🤖 Usage réel <b>Anthropic 2026</b></span></div>')
    m = M.copy()
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=[0, 1], y=[0, 1], mode="lines", line=dict(color=INK, width=2, dash="dash"),
                             hoverinfo="skip", showlegend=False))
    fig.add_annotation(x=.74, y=.8, text="si 2013 avait vu juste", showarrow=False, textangle=-27,
                       font=dict(size=15, color=INK))
    autres = m[m.notre_metier.isna()]
    fig.add_trace(go.Scatter(x=autres.risque_2013, y=autres.exposition_2026, mode="markers", name="665 métiers",
                             marker=dict(size=7, color="#C9BDB7", opacity=.7), text=autres.metier_us,
                             hovertemplate="%{text}<br>2013 : %{x:.0%} · 2026 : %{y:.0%}<extra></extra>"))
    nos = m[m.notre_metier.notna()]
    fig.add_trace(go.Scatter(x=nos.risque_2013, y=nos.exposition_2026, mode="markers+text", name="Nos 3 métiers",
                             marker=dict(size=18, color=CLARET, line=dict(color="white", width=2)),
                             text=nos.notre_metier.replace({"Ventes junior": "Vendeur junior"}), textposition=["top center" if n == "Développeur" else ("bottom left" if n == "Ventes junior" else "top left") for n in nos.notre_metier],
                             textfont=dict(size=16, color=INK)))
    plot_style(fig, 500)
    fig.update_xaxes(title="Risque d’automatisation prédit en 2013", tickformat=".0%", range=[-.02, 1.02])
    fig.update_yaxes(title="Tâches faites avec l’IA en 2026", tickformat=".0%", range=[-.02, 1.02],
                     showgrid=True, gridcolor="#EFE4DF")
    c1, c2 = st.columns([2.2, 1], gap="large")
    with c1:
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        m["g"] = m.occ_code.str[:2]
        ind = m[m.g == "51"]
        r, e = ind.risque_2013.mean(), ind.exposition_2026.mean()
        html(f'<div class="flip"><div class="flip-in">'
             f'<div class="face front"><div class="emo">👷‍♂️🔧</div><h3>Et les métiers manuels ?</h3>'
             f'<p>Plombier, électricien, maçon… L’IA va-t-elle les remplacer ?</p><span class="hint">Survolez pour découvrir ↻</span></div>'
             f'<div class="face back"><div class="eyebrow">Industrie · {len(ind)} métiers</div>'
             f'<div class="bar"><span>Risque prédit en 2013</span><div><i style="--w:{r:.0%};background:#C9BDB7"></i><b>{r:.0%}</b></div></div>'
             f'<div class="bar"><span>Tâches faites avec l’IA en 2026</span><div><i style="--w:{max(e, .01):.0%};background:{CLARET}"></i><b>{e:.0%}</b></div></div>'
             f'<p class="punch">L’IA touche le langage,<br>pas les mains. 🔧</p></div>'
             f'</div></div>')


def s_cout():
    html('<div class="act">2 · Le vrai coût</div>')
    html('<div class="h2">La licence : quelques milliers de dollars. Le vrai coût : l’humain qui surveille.</div>')
    d = SC[(SC.prix == "haut") & (SC.metier != "Développeur")]
    d = d[((d.metier == "Ventes junior") & (d.part_supervision == .25)) | ((d.metier == "Réceptionniste") & (d.part_supervision == .1))]
    noms = d.metier.replace({"Ventes junior": "Vendeur junior"})
    fig = go.Figure()
    fig.add_bar(y=noms, x=d.licence_usd, name="Licence de l’IA", orientation="h", marker_color=TEAL,
                text=[f"{v:,.0f} $".replace(",", " ") for v in d.licence_usd], textposition="inside")
    fig.add_bar(y=noms, x=d.cout_supervision_usd, name="Supervision humaine", orientation="h", marker_color=CLARET,
                text=[f"{v:,.0f} $".replace(",", " ") for v in d.cout_supervision_usd], textposition="inside")
    fig.add_bar(y=noms, x=d.cout_humain_usd - d.cout_ia_total_usd, name="Reste du coût d’un salarié", orientation="h",
                marker_color=PALE, text=[f"salarié : {v:,.0f} $".replace(",", " ") for v in d.cout_humain_usd],
                textposition="inside", insidetextanchor="end", textfont=dict(color=SOFT))
    plot_style(fig, 380)
    fig.update_xaxes(visible=False)
    fig.update_yaxes(tickfont=dict(size=18, color=INK))
    st.plotly_chart(fig, use_container_width=True)
    c1, c2 = st.columns(2)
    with c1:
        html('<div class="note"><b>Vendeur junior :</b> la supervision pèse <b>77 %</b> du coût de l’IA, plus de trois fois la licence.</div>')
    with c2:
        html('<div class="note"><b>Développeur :</b> 468 $ de licence par an, pas de supervision. Il garde son poste.</div>')


def s_simulateur():
    html('<div class="act">3 · Le simulateur</div>')
    looker("simulateur", 780)


def s_verdicts():
    html('<div class="act">4 · Les résultats</div>')
    looker("metiers", 780)


def s_microsoft():
    html('<div class="act">4 · Et dans la vraie vie ?</div>')
    html('<div class="h2">Et dans la vraie vie ? Le cas Microsoft</div>')
    cartes = [
        ("Accueil", "ok", "Rentable", TEAL, "500 M$",
         "économisés en un an dans les centres d’appels, avec des clients et des salariés plus satisfaits.",
         "Ça confirme notre résultat : l’accueil est le plus rentable."),
        ("Vente", "amber", "Fragile", "#A85A0B", "Petits clients",
         "confiés à l’IA, ce qui rapporte des dizaines de M$. Pour les autres, l’IA assiste les commerciaux.",
         "L’IA remplace seulement là où il faut peu la surveiller."),
        ("Développeur", "neutral", "Selon le gain de temps", INK, "20 à 30 %",
         "du code écrit par l’IA, mais aucun gain chiffré publié pour les développeurs.",
         "L’IA assiste sans remplacer, et le gain reste incertain."),
    ]
    blocs = "".join(
        f'<div class="rc" style="--c:{c}"><div class="top"><span class="job">{m}</span><span class="pill {cls}">{lab}</span></div>'
        f'<div class="kpi" style="border:0;margin-top:16px;padding-top:0"><b>{chiffre}</b></div>'
        f'<p class="txt" style="margin-top:6px">{txt}</p>'
        f'<p style="border-top:1px solid #EFE4DF;margin:16px 0 0;padding-top:14px;font-size:18px;font-weight:700;color:{INK};line-height:1.35">→ {lecture}</p></div>'
        for m, cls, lab, c, chiffre, txt, lecture in cartes)
    html(f'<div class="reco">{blocs}</div>')
    mais = ["Chiffres d’une présentation interne qui a fuité, <b>non vérifiés</b>.",
            "Microsoft <b>vend de l’IA</b> : elle a intérêt à montrer que ça marche.",
            "Aucun <b>coût de supervision</b> publié : c’est ce que notre simulateur rend visible."]
    items = "".join(f'<span style="flex:1">{m}</span>' for m in mais)
    html(f'<div class="retenir"><i>MAIS</i><div style="display:flex;gap:28px;flex:1">{items}</div></div>')
    html('<p class="src">Sources : Bloomberg, juillet 2025 · Satya Nadella, avril 2025 (relayé par TechCrunch)</p>')


def s_reco():
    html('<div class="act">5 · Que faire ?</div>')
    lignes = [
        ("L’IA fait bien la tâche <b>et</b> un humain vérifie peu", "ok", "Remplacer", "Accueil, prise de RDV, saisie de données"),
        ("L’IA fait bien la tâche <b>mais</b> il faut beaucoup vérifier", "amber", "Assister", "Vente, code, rédaction"),
        ("L’IA ne fait qu’une petite part des tâches du métier", "neutral", "Attendre", "Métiers manuels : BTP, industrie, soin")]
    rows = "".join(f'<tr><td>{si}</td><td><span class="pill {c}">{a.upper()}</span></td><td class="ex">{ex}</td></tr>' for si, c, a, ex in lignes)
    etapes = [("Lister les tâches répétitives", "Pas le métier entier : les tâches une par une."),
              ("Tester l’IA 3 mois sur une tâche", "Et chronométrer le temps passé à vérifier son travail."),
              ("Mettre ce vrai chiffre dans le simulateur", "Le verdict se recalcule avec vos données.")]
    steps = "".join(f'<div class="stp"><div class="n">{i}</div><div><b>{t}</b><span>{d}</span></div></div>' for i, (t, d) in enumerate(etapes, 1))
    html(f'<div class="grid2"><div class="box"><div class="eyebrow">La grille de décision</div><h3>Remplacer, assister ou attendre ?</h3>'
         f'<table class="dt"><tr><th>SI…</th><th>ALORS</th><th>EXEMPLES</th></tr>{rows}</table></div>'
         f'<div class="box"><div class="eyebrow">Et pour votre entreprise ?</div><h3>La méthode en 3 étapes</h3>{steps}</div></div>')
    html('<div class="retenir"><i>À RETENIR</i><span>L’IA ne remplace pas des métiers, elle remplace des tâches. Ce qui décide, ce n’est pas son prix : c’est le temps qu’un humain passe à la vérifier.</span></div>')



def s_revelation():
    html('<div class="act">Le moment de vérité</div>')
    html('<div class="h2">Vous aviez parié sur…</div>')
    votes = dict(U["votes"])
    n = sum(votes.values())
    if n == 0:
        st.info("Aucun vote reçu pour l’instant.")
        return
    vals = [votes.get(c, 0) for c in CHOIX]
    fig = go.Figure(go.Bar(x=[v / n for v in vals], y=CHOIX, orientation="h",
                           marker_color=[TEAL if c == BONNE else "#C9BDB7" for c in CHOIX],
                           text=[f"{v / n:.0%} ({v})" for v in vals], textposition="outside"))
    plot_style(fig, 360)
    fig.update_xaxes(visible=False, range=[0, 1.15])
    fig.update_yaxes(autorange="reversed", tickfont=dict(size=20, color=INK))
    fig.update_layout(transition=dict(duration=900))
    c1, c2 = st.columns([1.6, 1], gap="large")
    with c1:
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        top = max(CHOIX, key=lambda c: votes.get(c, 0))
        pct_ok = votes.get(BONNE, 0) / n
        html(f'<div class="card"><p>La bonne réponse</p><h3 style="color:{TEAL};font-size:34px">Réceptionniste</h3>'
             f'<p>Rentable dans tous les scénarios, même le pire : +5 414 $ par an.</p><br>'
             f'<p><b>{pct_ok:.0%}</b> d’entre vous l’avaient trouvée.'
             + (f' Le choix le plus fréquent : <b>{top.lower()}</b>.' if top != BONNE else '') + '</p></div>')


def s_conclusion():
    html('<div class="act">Conclusion</div>')
    html('<div class="h1">Le vrai coût de l’IA, ce n’est pas la licence. C’est l’humain qui la surveille.</div>')
    html('<p class="lede" style="font-size:24px">L’IA est rentable quand elle fait un travail simple, en volume, avec une qualité qu’on peut mesurer. Ailleurs, la question n’est pas de remplacer l’humain, mais de savoir combien d’humain garder autour d’elle.</p>')
    html('<p class="src">Limites : données américaines, hypothèses de supervision et de qualité estimées (d’où le simulateur), vue sur un an.</p>')
    html('<p style="font-size:22px;margin-top:24px"><b>Merci !</b> Clarisse, Elise, Maria, Océane</p>')


def s_carte():
    equipe = [("Clarisse", "Données et coût humain", "Nettoyage des sources, dashboard Looker Studio"),
              ("Elise", "Modèle de coût et recommandation", "Gain annuel, verdicts, présentation interactive"),
              ("Maria", "Coût réel de l’IA", "Prix des outils, supervision, BigQuery et dbt"),
              ("Océane", "Analyse de sensibilité", "Scénarios, points de bascule")]
    cartes = "".join(
        f'<div style="background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:18px;padding:20px 22px">'
        f'<div style="font-size:26px;font-weight:800;color:#fff">{n}</div>'
        f'<div style="font-size:13px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#F2A65A;margin:6px 0 10px">Consultante data</div>'
        f'<div style="font-size:17px;font-weight:700;color:#fff">{r}</div>'
        f'<div style="font-size:15px;color:#CFC6C2;margin-top:4px">{d}</div></div>'
        for n, r, d in equipe)
    c1, c2 = st.columns([2.4, 1], gap="large")
    with c1:
        html(f'<div style="background:{INK};border-radius:24px;padding:36px 40px">'
             f'<div style="font-size:15px;font-weight:800;letter-spacing:.1em;color:#F2A65A">MÉTIER VS IA · NOTRE ÉQUIPE</div>'
             f'<div style="font-size:clamp(44px,5vw,72px);font-weight:800;line-height:1.02;letter-spacing:-.02em;color:#fff;margin:10px 0 6px">Merci.</div>'
             f'<div style="font-size:24px;color:#CFC6C2;margin-bottom:26px">Des questions ? On vous écoute.</div>'
             f'<div style="display:grid;grid-template-columns:repeat(2,1fr);gap:16px">{cartes}</div></div>')
    with c2:
        st.image(qr_png("https://github.com/marialubelecka/lewagon-final-project#readme"), width=260)
        html('<p style="font-size:20px;font-weight:800;color:#1A1817;margin:6px 0 4px">Retrouvez notre étude</p>'
             '<p class="src">Méthode, sources, résultats et lien vers le simulateur : github.com/marialubelecka/lewagon-final-project</p>')


ETAPES = [("Ouverture et vote", s_ouverture), ("Le problème", s_probleme), ("Notre question", s_question),
          ("Le contexte (dashboard)", s_contexte), ("Les 665 métiers", s_nuage),
          ("Le vrai coût", s_cout), ("Le simulateur (dashboard)", s_simulateur), ("3 métiers, 3 verdicts (dashboard)", s_verdicts),
          ("Le cas Microsoft", s_microsoft), ("Que faire ?", s_reco), ("Révélation du vote", s_revelation), ("Merci", s_carte)]

with st.sidebar:
    st.markdown("**Réglages présentatrice**")
    st.session_state.app_url = st.text_input("Adresse de l’application (pour le QR code)", value=st.session_state.get("app_url") or APP_URL,
                                             placeholder="https://votre-app.streamlit.app")
    st.metric("Votes reçus", total_votes())
    if st.button("Remettre les votes à zéro"):
        with U["lock"]:
            U["votes"].clear()
    st.markdown("**Aller à**")
    for k, (nom, _) in enumerate(ETAPES):
        if st.button(f"{k + 1}. {nom}", key=f"go{k}", use_container_width=True):
            st.session_state.step = k

try:
    step = int(st.query_params.get("s", st.session_state.get("step", 0)))
except ValueError:
    step = 0
step = max(0, min(len(ETAPES) - 1, st.session_state.get("step", step)))
st.session_state.step = step

ETAPES[step][1]()

st.write("")
b1, mid, b2 = st.columns([1, 4, 1])
with b1:
    if st.button("‹ Précédent", use_container_width=True, disabled=step == 0):
        st.session_state.step = step - 1
        st.query_params["s"] = str(step - 1)
        st.rerun()
with mid:
    html(f'<p class="src" style="text-align:center;margin-top:12px">{step + 1} / {len(ETAPES)} · {ETAPES[step][0]}</p>')
with b2:
    if st.button("Suivant ›", use_container_width=True, disabled=step == len(ETAPES) - 1, type="primary"):
        st.session_state.step = step + 1
        st.query_params["s"] = str(step + 1)
        st.rerun()
