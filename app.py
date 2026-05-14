# Dashboard Streamlit – Analyse de la Consommation Énergétique


import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------------------------------------
# CONFIGURATION DE LA PAGE
# ---------------------------------------------------

st.set_page_config(
    page_title="Dashboard Énergie",
    page_icon="⚡",
    layout="wide"
)

# ---------------------------------------------------
# CHARGEMENT DES DONNÉES
# ---------------------------------------------------

@st.cache_data

def load_data():
    df = pd.read_csv("block_1.csv")

    # Renommer les colonnes
    df.columns = ["house_id", "datetime", "energy"]

    # Conversion des types
    df["datetime"] = pd.to_datetime(df["datetime"])
    df["energy"] = pd.to_numeric(df["energy"], errors="coerce")

    # Suppression des valeurs manquantes
    df = df.dropna()

    # Variables temporelles
    df["hour"] = df["datetime"].dt.hour
    df["day"] = df["datetime"].dt.day
    df["month"] = df["datetime"].dt.month
    df["weekday"] = df["datetime"].dt.day_name()

    return df


df = load_data()

# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------

st.sidebar.title("⚙️ Filtres")

selected_month = st.sidebar.multiselect(
    "Choisir les mois",
    sorted(df["month"].unique()),
    default=sorted(df["month"].unique())
)

filtered_df = df[df["month"].isin(selected_month)]

# ---------------------------------------------------
# TITRE
# ---------------------------------------------------

st.title("⚡ Dashboard de Consommation Énergétique")

st.markdown(
    """
    Cette application présente une analyse complète des habitudes de consommation énergétique.
    Le tableau de bord met en évidence les périodes de forte consommation,
    les tendances journalières ainsi que les comportements énergétiques globaux.
    """
)

# ---------------------------------------------------
# KPIs
# ---------------------------------------------------

st.subheader("📊 Indicateurs Clés")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Consommation Moyenne",
    round(filtered_df["energy"].mean(), 2)
)

col2.metric(
    "Consommation Maximale",
    round(filtered_df["energy"].max(), 2)
)

col3.metric(
    "Consommation Minimale",
    round(filtered_df["energy"].min(), 2)
)

col4.metric(
    "Nombre d'observations",
    filtered_df.shape[0]
)

# ---------------------------------------------------
# CONSOMMATION PAR HEURE
# ---------------------------------------------------

st.subheader("⏰ Consommation Moyenne par Heure")

hourly = filtered_df.groupby("hour")["energy"].mean()

fig1, ax1 = plt.subplots(figsize=(10,5))

ax1.plot(hourly.index, hourly.values, marker='o')
ax1.set_xlabel("Heure")
ax1.set_ylabel("Énergie")
ax1.grid(True)

st.pyplot(fig1)

st.markdown(
    """
    ### Analyse du graphique

    - Ce graphique montre l'évolution moyenne de la consommation énergétique selon les heures.
    - Les périodes de forte consommation apparaissent généralement en fin de journée.
    - Les faibles consommations observées pendant la nuit traduisent une baisse d'activité.
    - Les pics entre 17h et 21h indiquent probablement l'utilisation simultanée des équipements domestiques.
    """
)

# ---------------------------------------------------
# CONSOMMATION PAR JOUR
# ---------------------------------------------------

st.subheader("📅 Consommation Moyenne par Jour")

order_days = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

weekday_data = filtered_df.groupby("weekday")["energy"].mean()
weekday_data = weekday_data.reindex(order_days)

fig2, ax2 = plt.subplots(figsize=(10,5))

ax2.plot(weekday_data.index, weekday_data.values, marker='o')
ax2.set_xlabel("Jour")
ax2.set_ylabel("Énergie")
ax2.grid(True)

plt.xticks(rotation=45)

st.pyplot(fig2)

st.markdown(
    """
    ### Analyse du graphique

    - Ce graphique permet d'observer les variations de consommation selon les jours de la semaine.
    - Les différences entre les jours traduisent des habitudes de consommation distinctes.
    - Les jours ouvrables peuvent présenter une consommation plus stable.
    - Les week-ends montrent parfois des augmentations liées à une présence plus importante des habitants à domicile.
    """
)

# ---------------------------------------------------
# CONSOMMATION PAR MOIS
# ---------------------------------------------------

st.subheader("📈 Consommation Moyenne par Mois")

monthly = filtered_df.groupby("month")["energy"].mean()

fig3, ax3 = plt.subplots(figsize=(10,5))

ax3.plot(monthly.index, monthly.values, marker='o')
ax3.set_xlabel("Mois")
ax3.set_ylabel("Énergie")
ax3.grid(True)

st.pyplot(fig3)

st.markdown(
    """
    ### Analyse du graphique

    - Ce graphique présente l'évolution de la consommation énergétique au fil des mois.
    - Certaines périodes montrent des consommations plus élevées.
    - Ces variations peuvent être liées aux conditions climatiques ou aux habitudes saisonnières.
    - Une hausse prolongée de la consommation peut indiquer une demande énergétique importante.
    """
)

# ---------------------------------------------------
# DISTRIBUTION DES CONSOMMATIONS
# ---------------------------------------------------

st.subheader("📊 Distribution de la Consommation")

fig4, ax4 = plt.subplots(figsize=(10,5))

ax4.hist(filtered_df["energy"], bins=50)
ax4.set_xlabel("Énergie")
ax4.set_ylabel("Fréquence")

st.pyplot(fig4)

st.markdown(
    """
    ### Analyse du graphique

    - L'histogramme montre la répartition globale des consommations.
    - La majorité des observations se concentre autour des faibles et moyennes consommations.
    - Quelques valeurs extrêmes représentent des pics énergétiques importants.
    - Ces pics peuvent être liés à une forte utilisation simultanée d'appareils énergivores.
    """
)

# ---------------------------------------------------
# BOXPLOT
# ---------------------------------------------------

st.subheader("📦 Boxplot de la Consommation")

fig5, ax5 = plt.subplots(figsize=(10,4))

ax5.boxplot(filtered_df["energy"], vert=False)
ax5.set_xlabel("Énergie")

st.pyplot(fig5)

st.markdown(
    """
    ### Analyse du graphique

    - Le boxplot permet d'identifier les valeurs atypiques.
    - La présence de plusieurs valeurs extrêmes montre des périodes de surconsommation.
    - Ces anomalies peuvent révéler des comportements énergétiques inefficaces.
    - Une forte dispersion indique que la consommation varie considérablement selon les périodes.
    """
)

# ---------------------------------------------------
# HEATMAP
# ---------------------------------------------------

st.subheader("🔥 Heatmap des Consommations")

pivot = filtered_df.pivot_table(
    values="energy",
    index="weekday",
    columns="hour",
    aggfunc="mean"
)

pivot = pivot.reindex(order_days)

fig6, ax6 = plt.subplots(figsize=(14,6))

sns.heatmap(
    pivot,
    cmap="viridis",
    ax=ax6
)

st.pyplot(fig6)

st.markdown(
    """
    ### Analyse du graphique

    - La heatmap montre les périodes de forte et faible consommation.
    - Les zones les plus intenses correspondent aux heures où la demande énergétique est élevée.
    - Les soirées apparaissent comme les moments les plus énergivores.
    - Les périodes nocturnes restent les moins consommatrices.
    - Cette visualisation aide à détecter les moments critiques de surcharge énergétique.
    """
)

# ---------------------------------------------------
# ANALYSE DES PICS
# ---------------------------------------------------

st.subheader("⚠️ Analyse des Pics Énergétiques")

threshold = filtered_df["energy"].quantile(0.95)

peaks = filtered_df[filtered_df["energy"] > threshold]

hourly_peaks = peaks.groupby("hour")["energy"].count()

fig7, ax7 = plt.subplots(figsize=(10,5))

ax7.plot(hourly_peaks.index, hourly_peaks.values, marker='o')
ax7.set_xlabel("Heure")
ax7.set_ylabel("Nombre de pics")
ax7.grid(True)

st.pyplot(fig7)

st.markdown(
    f"""
    ### Analyse du graphique

    - Les pics énergétiques représentent les consommations supérieures au seuil critique.
    - Le seuil des pics est fixé au 95e percentile : {round(threshold,2)}.
    - Les heures présentant le plus de pics correspondent aux périodes de forte demande.
    - Une concentration importante de pics peut entraîner une surcharge du réseau.
    - Cette analyse permet d'identifier les heures nécessitant une meilleure gestion énergétique.
    """
)

# ---------------------------------------------------
# TABLE DES DONNÉES
# ---------------------------------------------------

st.subheader("🗂️ Aperçu des Données")

st.dataframe(filtered_df.head(100))

# ---------------------------------------------------
# CONCLUSION GLOBALE
# ---------------------------------------------------

st.header("🧠 Conclusion Générale")

st.write(
    """
    L'analyse du dataset met en évidence plusieurs tendances importantes :

    - La consommation énergétique varie fortement selon les heures de la journée.
    - Les pics apparaissent principalement en soirée.
    - Certaines périodes présentent des consommations exceptionnellement élevées.
    - Les habitudes énergétiques suivent des tendances temporelles claires.
    - Les variations observées montrent la nécessité d'une meilleure optimisation énergétique.
    """
)

# ---------------------------------------------------
# PROPOSITIONS DE SOLUTIONS
# ---------------------------------------------------

st.header("💡 Propositions de Solutions pour la Gestion Énergétique")

st.markdown(
    """
    ### 1. Réduction des pics de consommation

    - Encourager l'utilisation des appareils électriques en dehors des heures de pointe.
    - Mettre en place une tarification dynamique selon les heures.
    - Sensibiliser les utilisateurs aux périodes critiques.

    ### 2. Optimisation de la consommation domestique

    - Utiliser des équipements à faible consommation énergétique.
    - Éteindre les appareils inutilisés.
    - Installer des systèmes intelligents de gestion énergétique.

    ### 3. Intégration des énergies renouvelables

    - Encourager l'installation de panneaux solaires.
    - Utiliser des batteries de stockage pour réduire la pression sur le réseau.

    ### 4. Surveillance en temps réel

    - Mettre en place des tableaux de bord de suivi énergétique.
    - Détecter rapidement les anomalies et surconsommations.

    ### 5. Prévision des consommations

    - Utiliser des modèles de prédiction pour anticiper les pics.
    - Adapter la production énergétique selon la demande prévue.
    """
)

# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------

st.markdown("---")
st.markdown("Dashboard réalisé par Valentin S. DJIDONOU ,expert en Data scientist ⚡")
st.markdown("Email : djidonouvalentin4@gmail.com ⚡")
