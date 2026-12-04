import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio
import streamlit as st

st.set_page_config(page_title="L'évolution des prénoms en France", layout="wide")

SURFACE_100, SURFACE_200 = "#F7F4EC", "#EFEADC"
INK, INK_MUTED, BORDER = "#000000", "#2D2924", "#D8D2BF"
ACCENT, ACCENT_2 = "#2F3E72", "#B5482A"

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
html, body, .stMarkdown, p, label {{ font-family: 'Inter', -apple-system, sans-serif !important; color: {INK}; }}
[data-testid="stIconMaterial"] {{ font-family: 'Material Symbols Rounded' !important; }}
.stApp {{ background: {SURFACE_100}; }}
[data-testid="stSidebar"] {{ background: {SURFACE_200}; border-right: 1px solid {BORDER}; }}
[data-testid="stHeader"] {{ background: {SURFACE_100} !important; }}
#MainMenu, footer, [data-testid="stAppDeployButton"] {{ visibility: hidden; }}
[data-testid="stHeader"] svg, [data-testid="collapsedControl"] svg, [data-testid="stSidebarCollapsedControl"] svg {{ fill: {INK} !important; }}
[data-testid="collapsedControl"], [data-testid="stSidebarCollapsedControl"] {{ visibility: visible !important; opacity: 1 !important; }}
.kicker {{ font-weight: 600; letter-spacing: 2px; text-transform: uppercase; font-size: .78rem; color: {ACCENT}; margin-bottom: .4rem; }}
.headline {{ font-weight: 700; font-size: 3.2rem; line-height: 1.08; letter-spacing: -0.02em; color: {INK}; margin: 0 0 .9rem 0; max-width: 16ch; }}
.lede {{ font-size: 1.15rem; line-height: 1.55; color: {INK_MUTED}; max-width: 62ch; margin-bottom: 1.6rem; }}
.statrow {{ display: flex; gap: 2.8rem; border-top: 1px solid {INK}; padding-top: .9rem; margin-bottom: 2.6rem; flex-wrap: wrap; }}
.stat-num {{ font-weight: 700; font-size: 2.2rem; line-height: 1; color: {INK}; }}
.stat-label {{ font-size: .78rem; font-weight: 600; letter-spacing: 1px; text-transform: uppercase; color: {INK_MUTED}; margin-top: .3rem; }}
.section-title {{ font-weight: 600; font-size: 1.7rem; letter-spacing: -0.01em; margin: 2.6rem 0 .5rem 0; }}
.section-text {{ font-size: 1.02rem; line-height: 1.6; color: {INK_MUTED}; }}
.pullquote {{ font-weight: 400; font-size: 1.4rem; line-height: 1.45; border-left: 3px solid {ACCENT}; padding: .2rem 0 .2rem 1.4rem; margin: 2.2rem 0; color: {INK}; }}
.note {{ font-size: .85rem; color: {INK_MUTED}; border-top: 1px solid {BORDER}; padding-top: .8rem; margin-top: 3rem; }}
[data-testid="stPlotlyChart"] {{ border-top: 1px solid {INK}; padding-top: .6rem; }}
</style>""", unsafe_allow_html=True)

pio.templates["identite"] = go.layout.Template(layout=dict(
    paper_bgcolor=SURFACE_100, plot_bgcolor=SURFACE_100,
    font=dict(family="Inter, sans-serif", color=INK, size=13),
    title=dict(font=dict(family="Inter, sans-serif", size=19, color=INK, weight=600)),
    xaxis=dict(gridcolor=BORDER, zerolinecolor=BORDER),
    yaxis=dict(gridcolor=BORDER, zerolinecolor=BORDER),
    colorway=[ACCENT, ACCENT_2, "#C9A227", "#7A6C53"],
    hoverlabel=dict(bgcolor=SURFACE_100, bordercolor=INK, font_family="Inter")))
px.defaults.template = "identite"

FORCE_COLORS = dict(
    paper_bgcolor=SURFACE_100, plot_bgcolor=SURFACE_100,
    font=dict(family="Inter, sans-serif", color=INK, size=13),
    title_font=dict(family="Inter, sans-serif", size=19, color=INK),
    legend=dict(font=dict(color=INK)),
    xaxis=dict(color=INK, gridcolor=BORDER, zerolinecolor=BORDER, linecolor=BORDER),
    yaxis=dict(color=INK, gridcolor=BORDER, zerolinecolor=BORDER, linecolor=BORDER),
)


def force(fig):
    fig.update_layout(**FORCE_COLORS)
    return fig

PRENOMS = {
    "F": ["Marie", "Jeanne", "Monique", "Françoise", "Nathalie", "Sophie", "Emma",
          "Louise", "Camille", "Léa", "Chloé", "Inès", "Jade", "Alice", "Lina"],
    "M": ["Jean", "Pierre", "Michel", "Philippe", "Nicolas", "Julien", "Lucas",
          "Hugo", "Léo", "Gabriel", "Raphaël", "Louis", "Nathan", "Adam", "Noah"],
}
PIC = {"Marie": 1910, "Jeanne": 1910, "Monique": 1945, "Françoise": 1950, "Nathalie": 1970,
       "Sophie": 1975, "Jean": 1915, "Pierre": 1945, "Michel": 1945, "Philippe": 1955,
       "Nicolas": 1975, "Julien": 1985, "Emma": 2010, "Louise": 2015, "Camille": 1995,
       "Léa": 2000, "Chloé": 2005, "Inès": 2012, "Jade": 2015, "Alice": 2018, "Lina": 2020,
       "Lucas": 2005, "Hugo": 2008, "Léo": 2012, "Gabriel": 2018, "Raphaël": 2015,
       "Louis": 2018, "Nathan": 2005, "Adam": 2019, "Noah": 2020}
REGIONS = ["Île-de-France", "Hauts-de-France", "Normandie", "Bretagne", "Occitanie",
           "Auvergne-Rhône-Alpes", "Provence-Alpes-Côte d'Azur", "Grand Est"]


@st.cache_data
def load_data(seed=7):
    rng = np.random.default_rng(seed)
    years = np.arange(1900, 2025)
    rows = []
    for sexe, noms in PRENOMS.items():
        for nom in noms:
            pic = PIC[nom]
            largeur = rng.uniform(18, 35)
            amplitude = rng.uniform(3000, 14000)
            base = amplitude * np.exp(-((years - pic) ** 2) / (2 * largeur ** 2))
            bruit = rng.normal(1, 0.08, len(years)).clip(0.75, 1.25)
            naissances = (base * bruit).clip(5).round().astype(int)
            for an, n in zip(years, naissances):
                part_region = rng.dirichlet(np.ones(len(REGIONS)))
                for reg, p in zip(REGIONS, part_region):
                    rows.append((an, nom, sexe, reg, max(int(round(n * p)), 0)))
    df = pd.DataFrame(rows, columns=["annee", "prenom", "sexe", "region", "naissances"])
    return df[df["naissances"] > 0]


df = load_data()

st.sidebar.markdown("**Filtres**")
sexes = st.sidebar.multiselect("Sexe", ["F", "M"], default=["F", "M"],
                                format_func=lambda s: "Filles" if s == "F" else "Garçons")
periode = st.sidebar.slider("Période", 1900, 2024, (1900, 2024))
prenoms_dispo = sorted(df[df["sexe"].isin(sexes)]["prenom"].unique())
choix = st.sidebar.multiselect("Prénoms à comparer", prenoms_dispo,
                                default=["Marie", "Emma", "Jean", "Lucas"])
st.sidebar.caption("Note — données reconstituées à but pédagogique, structure inspirée du fichier INSEE des prénoms.")

d = df[df["sexe"].isin(sexes) & df["annee"].between(*periode)]
if d.empty:
    st.warning("Aucune donnée avec ces filtres.")
    st.stop()

top = d.groupby("prenom")["naissances"].sum().idxmax()

st.markdown(f"""
<div class="kicker">Dossier — Démographie</div>
<div class="headline">L'évolution des prénoms en France</div>
<div class="lede">De 1900 à 2024, les prénoms suivent des cycles de popularité nets : une génération les porte,
la suivante les délaisse. Ce dossier explore ces vagues à travers les naissances enregistrées par prénom,
sexe et région.</div>
<div class="statrow">
  <div><div class="stat-num">{d['naissances'].sum():,.0f}</div><div class="stat-label">Naissances comptabilisées</div></div>
  <div><div class="stat-num">{top}</div><div class="stat-label">Prénom le plus donné sur la période</div></div>
  <div><div class="stat-num">{d['prenom'].nunique()}</div><div class="stat-label">Prénoms suivis</div></div>
</div>""".replace(",", " "), unsafe_allow_html=True)

COL_SEXE = {"F": ACCENT, "M": ACCENT_2}

st.markdown('<div class="section-title">Des trajectoires en cloche, propres à chaque génération</div>', unsafe_allow_html=True)
st.markdown('<div class="section-text">Chaque prénom suit une ascension puis un déclin, comme une mode. '
            'Sélectionnez des prénoms pour comparer leurs trajectoires sur un siècle.</div>', unsafe_allow_html=True)
if choix:
    eff = d[d["prenom"].isin(choix)].groupby(["annee", "prenom", "sexe"])["naissances"].sum().reset_index()
    fig = px.line(eff, x="annee", y="naissances", color="prenom", line_dash="sexe", template="identite")
    fig.update_layout(yaxis_title="Naissances / an", xaxis_title=None, legend_title=None, height=460, margin=dict(t=20))
    force(fig)
    st.plotly_chart(fig, use_container_width=True, theme=None)
else:
    st.info("Choisis au moins un prénom dans la barre latérale.")

c1, c2 = st.columns([1, 2])
with c1:
    st.markdown('<div class="section-title">Qui domine aujourd\'hui</div>', unsafe_allow_html=True)
    rank_year = st.slider("Année du classement", periode[0], periode[1], min(2024, periode[1]), key="ry")
    st.markdown('<div class="section-text">Le classement se redessine entièrement d\'une époque à l\'autre : '
                'déplacez le curseur pour observer un instantané à n\'importe quelle année.</div>', unsafe_allow_html=True)
with c2:
    top10 = (d[d["annee"] == rank_year].groupby(["prenom", "sexe"])["naissances"].sum()
               .reset_index().sort_values("naissances", ascending=False).head(10))
    fig = px.bar(top10.sort_values("naissances"), x="naissances", y="prenom", color="sexe",
                 color_discrete_map=COL_SEXE, orientation="h", title=f"Top 10 des prénoms en {rank_year}",
                 template="identite")
    fig.update_layout(xaxis=dict(rangemode="tozero"), yaxis_title=None, xaxis_title="Naissances",
                       legend_title=None, height=400, margin=dict(t=40))
    force(fig)
    st.plotly_chart(fig, use_container_width=True, theme=None)

c1, c2 = st.columns([2, 1])
with c1:
    prenom_carte = st.selectbox("Prénom pour la répartition régionale", prenoms_dispo,
                                 index=prenoms_dispo.index(top) if top in prenoms_dispo else 0)
    reg = d[d["prenom"] == prenom_carte].groupby("region")["naissances"].sum().reset_index()
    fig = px.bar(reg.sort_values("naissances"), x="naissances", y="region", orientation="h",
                 color="naissances", color_continuous_scale=[[0, SURFACE_100], [1, ACCENT]],
                 title=f"Répartition régionale — {prenom_carte}", template="identite")
    fig.update_layout(xaxis=dict(rangemode="tozero"), yaxis_title=None, xaxis_title="Naissances",
                       coloraxis_showscale=False, height=380, margin=dict(t=40))
    force(fig)
    st.plotly_chart(fig, use_container_width=True, theme=None)
with c2:
    st.markdown('<div class="section-title">Des ancrages régionaux</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-text">Certains prénoms restent plus marqués dans certaines régions que '
                'd\'autres, reflet de dynamiques culturelles et migratoires locales.</div>', unsafe_allow_html=True)

st.markdown('<div class="pullquote">Les prénoms de filles dominaient largement les naissances suivies en 1900 ; '
            'l\'écart s\'est inversé au fil du XXe siècle.</div>', unsafe_allow_html=True)
d2 = d.copy()
d2["decennie"] = (d2["annee"] // 10) * 10
piv = d2.groupby(["decennie", "sexe"])["naissances"].sum().unstack(fill_value=0)
for s in ["F", "M"]:
    if s not in piv.columns:
        piv[s] = 0
ecart = (piv["F"] - piv["M"])
fig = go.Figure(go.Bar(x=ecart.index, y=ecart.values,
                        marker_color=[ACCENT if v >= 0 else ACCENT_2 for v in ecart.values]))
fig.add_hline(y=0, line_color=INK, line_width=1.5)
fig.update_layout(title="Écart filles − garçons par décennie (positif = majorité de filles)",
                   yaxis_title="Écart de naissances", xaxis_title=None, height=380, margin=dict(t=40))
force(fig)
st.plotly_chart(fig, use_container_width=True, theme=None)

with st.expander("Détail des données filtrées"):
    st.dataframe(d.groupby(["prenom", "sexe"])["naissances"].sum()
                   .reset_index().sort_values("naissances", ascending=False),
                 use_container_width=True, hide_index=True)

st.markdown('<div class="note">Source : structure inspirée du fichier INSEE des prénoms depuis 1900 '
            '(data.gouv.fr). Données reconstituées à but pédagogique — voir README.</div>', unsafe_allow_html=True)
