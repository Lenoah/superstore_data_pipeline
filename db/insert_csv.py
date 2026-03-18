import pandas as pd
import sys
from sqlalchemy import create_engine
from config.settings import CSV_FILE

def insert_csv(engine):
    """
    Lit le CSV Superstore et insère les données dans PostgreSQL.
    """
    try:
        # Lecture du CSV
        df = pd.read_csv(CSV_FILE, encoding='latin-1')
        print(f"📊 CSV chargé : {len(df)} lignes")

        # Conversion des dates
        for col in ['Order Date', 'Ship Date']:
            df[col] = pd.to_datetime(df[col], errors='coerce')  # éviter crash si format incorrect

        
        # Tables de référence
        
        reference_tables = {
            'segment': {'cols': ['Segment'], 'rename': {'Segment': 'segment'}},
            'ship_mode': {'cols': ['Ship Mode'], 'rename': {'Ship Mode': 'ship_mode'}},
            'region': {'cols': ['Region'], 'rename': {'Region': 'region'}},
            'category': {'cols': ['Category'], 'rename': {'Category': 'category'}}
        }

        for table, config in reference_tables.items():
            df[config['cols']].drop_duplicates().rename(columns=config['rename']).to_sql(
                table, engine, if_exists='append', index=False
            )
            print(f"  ✅ {table} insérée")

       
        # Hiérarchie géographique
       
        states = df[['State', 'Country', 'Region']].drop_duplicates().rename(
            columns={'State': 'state', 'Country': 'country', 'Region': 'region'}
        )
        states.to_sql('state', engine, if_exists='append', index=False)
        print("  ✅ state insérée")

        cities = df[['City', 'State']].drop_duplicates().rename(
            columns={'City': 'city', 'State': 'state'}
        )
        cities.to_sql('city', engine, if_exists='append', index=False)
        print("  ✅ city insérée")

        
        # Produits
       
        df[['Sub-Category', 'Category']].drop_duplicates().rename(
            columns={'Sub-Category': 'sub_category', 'Category': 'category'}
        ).to_sql('sub_category', engine, if_exists='append', index=False)
        print("  ✅ sub_category insérée")

        df[['Product ID', 'Product Name']].drop_duplicates().rename(
            columns={'Product ID': 'product_id', 'Product Name': 'product_name'}
        ).to_sql('product', engine, if_exists='append', index=False)
        print("  ✅ product inséré")

        prod_subcat = df[['Product ID', 'Product Name', 'Sub-Category']].drop_duplicates().rename(
            columns={'Product ID': 'product_id', 'Product Name': 'product_name', 'Sub-Category': 'sub_category'}
        )
        prod_subcat['date_ajout'] = pd.Timestamp.now()
        prod_subcat.to_sql('product_sub_category', engine, if_exists='append', index=False)
        print("  ✅ product_sub_category insérée")

       
        # Clients
        
        clients = df[['Customer ID', 'Customer Name', 'Segment', 'City','State', 'Postal Code']].drop_duplicates('Customer ID').rename(
            columns={
                'Customer ID': 'customer_id',
                'Customer Name': 'customer_name',
                'Segment': 'segment',
                'City': 'city',
                'State': 'state',
                'Postal Code': 'postal_code'
            }
        )
        clients.to_sql('client', engine, if_exists='append', index=False)
        print("  ✅ client inséré")

        
        # Commandes
       
        orders = df[['Order ID', 'Customer ID', 'Ship Mode', 'Order Date', 'Ship Date']].drop_duplicates('Order ID').rename(
            columns={
                'Order ID': 'order_id',
                'Customer ID': 'customer_id',
                'Ship Mode': 'ship_mode',
                'Order Date': 'order_date',
                'Ship Date': 'ship_date'
            }
        )
        orders.to_sql('orders', engine, if_exists='append', index=False)
        print("  ✅ orders insérées")

        
        # Lignes de commande
        
        lignes = df[['Row ID', 'Order ID', 'Product ID', 'Product Name', 'Quantity', 'Sales', 'Discount', 'Profit']].rename(
            columns={
                'Row ID': 'row_id',
                'Order ID': 'order_id',
                'Product ID': 'product_id',
                'Product Name': 'product_name',
                'Quantity': 'quantity',
                'Sales': 'sales',
                'Discount': 'discount',
                'Profit': 'profit'
            }
        )
        lignes.to_sql('ligne_order', engine, if_exists='append', index=False)
        print("  ✅ ligne_order insérée")

        print("🎉 Import CSV → PostgreSQL terminé avec succès !")

    except Exception as e:
        print(f"❌ Erreur lors de l'import CSV : {e}")
        sys.exit(1)
