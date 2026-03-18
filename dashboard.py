import streamlit as st
import pandas as pd
from rethinkdb import RethinkDB
import plotly.express as px
import plotly.graph_objects as go

import os
from config.settings import RETHINKDB_HOST, RETHINKDB_PORT, RETHINKDB_DB as DEFAULT_RETHINKDB_DB

# Utiliser la variable d'environnement si définie, sinon utiliser settings
RETHINKDB_DB = os.getenv('DASHBOARD_RETHINKDB_DB', DEFAULT_RETHINKDB_DB)

#from config.settings import RETHINKDB_HOST, RETHINKDB_PORT, RETHINKDB_DB

st.set_page_config(page_title="Superstore Dashboard", layout="wide")
r = RethinkDB()

# --- 1. FONCTIONS DE CHARGEMENT DE DONNÉES ---
@st.cache_data(ttl=600)
def load_data():
    """Connecte à RethinkDB et récupère les données."""
    try:
        conn = r.connect(host=RETHINKDB_HOST, port=RETHINKDB_PORT, db=RETHINKDB_DB)
        
        df_lines = pd.DataFrame(list(r.table('order_lines').run(conn)))
        df_orders = pd.DataFrame(list(r.table('orders').run(conn)))
        df_products = pd.DataFrame(list(r.table('products').run(conn)))
        df_customers = pd.DataFrame(list(r.table('customers').run(conn)))
        
        conn.close()
        
        if df_lines.empty:
            return pd.DataFrame()

        # Jointures
        main_df = pd.merge(df_lines, df_orders, on='orderId', how='left')
        main_df = pd.merge(main_df, df_products, on='productId', how='left')
        main_df = pd.merge(main_df, df_customers, on='customerId', how='left')
        
        # Dates
        main_df['orderDate'] = pd.to_datetime(main_df['orderDate'])
        main_df['year_month'] = main_df['orderDate'].dt.to_period('M').astype(str)
        main_df['year'] = main_df['orderDate'].dt.year
        
        return main_df

    except Exception as e:
        st.error(f"Erreur de connexion à RethinkDB : {e}")
        return pd.DataFrame()

# CHARGEMENT
with st.spinner('Chargement des données depuis RethinkDB...'):
    df = load_data()

if df.empty:
    st.warning("Aucune donnée trouvée ou erreur de connexion.")
    st.stop()

# --- SIDEBAR (FILTRES MODIFIÉS) ---
st.sidebar.header("🔍 Filtres")

# --- NOUVEAU FILTRE ANNÉE (SLIDER) ---
min_year = int(df['year'].min())
max_year = int(df['year'].max())

selected_years = st.sidebar.slider(
    "Période d'analyse",
    min_value=min_year,
    max_value=max_year,
    value=(min_year, max_year),
    step=1
)
start_year, end_year = selected_years

# Feedback visuel sur la durée (Pour le prof)
duration = end_year - start_year + 1
st.sidebar.caption(f"📅 Durée : **{duration} an(s)** sélectionné(s)")

# Filtres classiques
regions = sorted(df['region'].unique())
selected_region = st.sidebar.multiselect("Région", regions, default=regions)

categories = sorted(df['category'].unique())
selected_category = st.sidebar.multiselect("Catégorie", categories, default=categories)

# Application des filtres (Logique mise à jour pour le range d'années)
filtered_df = df[
    (df['year'] >= start_year) & 
    (df['year'] <= end_year) &
    (df['region'].isin(selected_region)) &
    (df['category'].isin(selected_category))
]

# --- PAGE PRINCIPALE ---
st.title("📊 Superstore Analytics Dashboard")
st.markdown("Vue d'ensemble des performances commerciales basées sur les données RethinkDB.")

# KPIs
total_sales = filtered_df['sales'].sum()
total_profit = filtered_df['profit'].sum()
profit_margin = (total_profit / total_sales) * 100 if total_sales > 0 else 0
total_orders = filtered_df['orderId'].nunique()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Chiffre d'Affaires", f"${total_sales:,.2f}")
col2.metric("Profit Total", f"${total_profit:,.2f}", delta_color="normal")
col3.metric("Marge Bénéficiaire", f"{profit_margin:.2f}%")
col4.metric("Commandes Uniques", f"{total_orders:,}")

st.markdown("---")

# GRAPHIQUES TEMPORELS
col_left, col_right = st.columns([2, 1])

with col_left:
    st.subheader("📈 Évolution des Ventes et Profits")
    monthly_data = filtered_df.groupby('year_month')[['sales', 'profit']].sum().reset_index()
    
    fig_line = px.line(monthly_data, x='year_month', y=['sales', 'profit'], 
                       labels={'value': 'Montant ($)', 'year_month': 'Mois', 'variable': 'Métrique'},
                       title=f"Ventes vs Profit ({start_year}-{end_year})",
                       color_discrete_map={"sales": "#3366CC", "profit": "#109618"})
    st.plotly_chart(fig_line, use_container_width=True)

with col_right:
    st.subheader("📦 Par Catégorie")
    fig_pie = px.pie(filtered_df, names='category', values='sales', 
                     title="Répartition du CA par Catégorie",
                     hole=0.4)
    st.plotly_chart(fig_pie, use_container_width=True)

# ANALYSE GÉOGRAPHIQUE & PRODUIT
col_geo, col_prod = st.columns(2)

with col_geo:
    st.subheader("🗺️ Profit par État (Interactif)")
    
    us_state_to_abbrev = {
        "Alabama": "AL", "Alaska": "AK", "Arizona": "AZ", "Arkansas": "AR", "California": "CA",
        "Colorado": "CO", "Connecticut": "CT", "Delaware": "DE", "Florida": "FL", "Georgia": "GA",
        "Hawaii": "HI", "Idaho": "ID", "Illinois": "IL", "Indiana": "IN", "Iowa": "IA",
        "Kansas": "KS", "Kentucky": "KY", "Louisiana": "LA", "Maine": "ME", "Maryland": "MD",
        "Massachusetts": "MA", "Michigan": "MI", "Minnesota": "MN", "Mississippi": "MS",
        "Missouri": "MO", "Montana": "MT", "Nebraska": "NE", "Nevada": "NV", "New Hampshire": "NH",
        "New Jersey": "NJ", "New Mexico": "NM", "New York": "NY", "North Carolina": "NC",
        "North Dakota": "ND", "Ohio": "OH", "Oklahoma": "OK", "Oregon": "OR", "Pennsylvania": "PA",
        "Rhode Island": "RI", "South Carolina": "SC", "South Dakota": "SD", "Tennessee": "TN",
        "Texas": "TX", "Utah": "UT", "Vermont": "VT", "Virginia": "VA", "Washington": "WA",
        "West Virginia": "WV", "Wisconsin": "WI", "Wyoming": "WY", "District of Columbia": "DC"
    }

    state_data = filtered_df.groupby('state').agg({
        'profit': 'sum', 'sales': 'sum', 'customerId': 'nunique', 'orderId': 'nunique'
    }).reset_index()

    state_data['state_code'] = state_data['state'].map(us_state_to_abbrev)

    fig_map = px.choropleth(state_data, 
                            locations='state_code', 
                            locationmode="USA-states", 
                            color='profit',
                            scope="usa",
                            hover_name='state',
                            hover_data={'state_code': False, 'profit': ':$.2f', 'sales': ':$.2f', 'customerId': True, 'orderId': True},
                            color_continuous_scale="RdBu", 
                            range_color=[-5000, 20000], 
                            title="Rentabilité géographique (USA)")
    
    fig_map.update_layout(margin={"r":0,"t":0,"l":0,"b":0})
    st.plotly_chart(fig_map, use_container_width=True)

with col_prod:
    st.subheader("🏆 Top 10 Sous-Catégories (Ventes)")
    sub_cat_data = filtered_df.groupby('subCategory')['sales'].sum().sort_values(ascending=False).head(10).reset_index()
    
    fig_bar = px.bar(sub_cat_data, x='sales', y='subCategory', orientation='h',
                     title="Meilleures sous-catégories",
                     color='sales', color_continuous_scale='Viridis')
    fig_bar.update_layout(yaxis={'categoryorder':'total ascending'})
    st.plotly_chart(fig_bar, use_container_width=True)

# LIGNE 5 : TOP PRODUITS
st.subheader("🥇 Top Produits : Ventes vs Rentabilité")

col_top_sales, col_top_profit = st.columns(2)

product_perf = filtered_df.groupby('productName')[['sales', 'profit']].sum().reset_index()
product_perf['short_name'] = product_perf['productName'].apply(lambda x: x[:40] + '...' if len(x) > 40 else x)

with col_top_sales:
    st.caption("Les produits qui génèrent le plus de **Chiffre d'Affaires**")
    top_sales_df = product_perf.sort_values(by='sales', ascending=False).head(10)
    fig_top_sales = px.bar(top_sales_df, x='sales', y='short_name', orientation='h',
                           title="Top 10 Ventes ($)", color='sales', color_continuous_scale='Blues', hover_data=['productName']) 
    fig_top_sales.update_layout(yaxis=dict(autorange="reversed"))
    st.plotly_chart(fig_top_sales, use_container_width=True)

with col_top_profit:
    st.caption("Les produits qui génèrent le plus de **Marge Nette**")
    top_profit_df = product_perf.sort_values(by='profit', ascending=False).head(10)
    fig_top_profit = px.bar(top_profit_df, x='profit', y='short_name', orientation='h',
                            title="Top 10 Profit ($)", color='profit', color_continuous_scale='Greens', hover_data=['productName'])
    fig_top_profit.update_layout(yaxis=dict(autorange="reversed"))
    st.plotly_chart(fig_top_profit, use_container_width=True)

st.markdown("---")
st.subheader("📋 Analyses Détaillées")

tab1, tab2, tab3, tab4 = st.tabs(["🏆 Top Produits", "🌍 Performance Régionale", "👥 Segments Clients", "📦 Catégories"])

# ONGLETS (Code inchangé mais utilisant filtered_df qui est maintenant à jour avec le slider)
with tab1:
    view_type = st.radio("Afficher :", ["✅ Les plus rentables (Top 10)", "❌ Les moins rentables (Flop 10)"], horizontal=True)
    product_stats = filtered_df.groupby(['productName', 'category']).agg({'sales': 'sum', 'profit': 'sum'}).reset_index()
    product_stats['Marge (%)'] = (product_stats['profit'] / product_stats['sales']) * 100
    
    if "✅" in view_type:
        data = product_stats.sort_values(by='profit', ascending=False).head(10)
        st.dataframe(data, column_config={"productName": "Nom du Produit", "category": "Catégorie", "sales": st.column_config.NumberColumn("Ventes", format="$%.2f"), "profit": st.column_config.NumberColumn("Profit", format="$%.2f"), "Marge (%)": st.column_config.ProgressColumn("Marge", format="%.1f%%", min_value=0, max_value=100)}, hide_index=True, use_container_width=True)
    else:
        data = product_stats.sort_values(by='profit', ascending=True).head(10)
        st.error("⚠️ Attention : Ces produits génèrent des pertes importantes.")
        st.dataframe(data, column_config={"productName": "Nom du Produit", "category": "Catégorie", "sales": st.column_config.NumberColumn("Ventes", format="$%.2f"), "profit": st.column_config.NumberColumn("Perte", format="$%.2f"), "Marge (%)": st.column_config.NumberColumn("Marge Négative", format="%.1f%%")}, hide_index=True, use_container_width=True)

with tab2:
    region_stats = filtered_df.groupby('region').agg({'sales': 'sum', 'profit': 'sum', 'orderId': 'nunique'}).reset_index()
    region_stats['Marge (%)'] = (region_stats['profit'] / region_stats['sales']) * 100
    st.dataframe(region_stats.sort_values(by='sales', ascending=False), column_config={"region": "Région", "sales": st.column_config.NumberColumn("Ventes Totales", format="$%.2f"), "profit": st.column_config.NumberColumn("Profit Total", format="$%.2f"), "orderId": "Nb Commandes", "Marge (%)": st.column_config.ProgressColumn("Rentabilité", format="%.1f%%", min_value=0, max_value=30)}, hide_index=True, use_container_width=True)

with tab3:
    segment_stats = filtered_df.groupby('segment').agg({'sales': 'sum', 'profit': 'sum', 'customerId': 'nunique'}).reset_index()
    segment_stats['Val. Moy/Client'] = segment_stats['sales'] / segment_stats['customerId']
    st.dataframe(segment_stats, column_config={"segment": "Type de Client", "sales": st.column_config.NumberColumn("CA Total", format="$%.2f"), "profit": st.column_config.NumberColumn("Profit", format="$%.2f"), "customerId": "Nb Clients Uniques", "Val. Moy/Client": st.column_config.NumberColumn("Val. Moy/Client", format="$%.2f")}, hide_index=True, use_container_width=True)

with tab4:
    cat_stats = filtered_df.groupby('category').agg({'sales': 'sum', 'profit': 'sum', 'productId': 'count'}).reset_index()
    cat_stats['Marge (%)'] = (cat_stats['profit'] / cat_stats['sales']) * 100
    st.dataframe(cat_stats.sort_values(by='sales', ascending=False), column_config={"category": "Catégorie", "sales": st.column_config.NumberColumn("Ventes", format="$%.2f"), "profit": st.column_config.NumberColumn("Profit", format="$%.2f"), "productId": "Volume (Qté)", "Marge (%)": st.column_config.ProgressColumn("Marge", format="%.1f%%", min_value=0, max_value=30)}, hide_index=True, use_container_width=True)

# DONNÉES BRUTES AVEC SLIDER
st.markdown("---")
with st.expander("🔍 Voir les données brutes (Tableau complet)"):
    st.write(f"Ce jeu de données contient au total **{len(filtered_df)} lignes** après filtrage.")
    rows_to_show = st.slider("Nombre de lignes à afficher :", min_value=5, max_value=len(filtered_df), value=100, step=50)
    st.dataframe(filtered_df.head(rows_to_show), use_container_width=True)
    
    csv = filtered_df.head(rows_to_show).to_csv(index=False).encode('utf-8')
    st.download_button(label="📥 Télécharger ces données en CSV", data=csv, file_name='superstore_data_export.csv', mime='text/csv')