from rethinkdb import RethinkDB
import json
from config.settings import RETHINKDB_HOST, RETHINKDB_PORT, RETHINKDB_DB as DEFAULT_RETHINKDB_DB, JSON_OUTPUT as DEFAULT_JSON_OUTPUT

r = RethinkDB()

def import_json_to_rethinkdb(rethinkdb_db=None, json_file=None):
    """
    Crée la base de données RethinkDB avec structure normalisée (tables séparées)

    Args:
        rethinkdb_db (str, optional): RethinkDB database name. If None, uses settings.RETHINKDB_DB
        json_file (str, optional): JSON file path. If None, uses settings.JSON_OUTPUT
    """
    db_name = rethinkdb_db if rethinkdb_db is not None else DEFAULT_RETHINKDB_DB
    json_path = json_file if json_file is not None else DEFAULT_JSON_OUTPUT

    try:
        # 1. CONNEXION
        print("🔌 Connexion à RethinkDB...")
        conn = r.connect(host=RETHINKDB_HOST, port=RETHINKDB_PORT)
        print("✅ Connecté à RethinkDB")

        # 2. CRÉER LA BASE DE DONNÉES
        print(f"\n📦 Création de la base de données '{db_name}'...")
        try:
            r.db_create(db_name).run(conn)
            print(f"✅ Base de données '{db_name}' créée")
        except r.errors.ReqlRuntimeError as e:
            if "already exists" in str(e):
                print(f"⚠️  Base de données existe déjà")

        conn.use(db_name)
        
        # 3. CRÉER LES TABLES
        print(f"\n📋 Création des tables...")
        
        tables = [
            ('customers', 'customerId'),
            ('orders', 'orderId'),
            ('order_lines', 'rowId'),
            ('products', 'productId')
        ]
        
        for table_name, primary_key in tables:
            try:
                r.table_create(table_name, primary_key=primary_key).run(conn)
                print(f"  ✅ Table '{table_name}' créée")
            except r.errors.ReqlRuntimeError as e:
                if "already exists" in str(e):
                    print(f"  ⚠️  Table '{table_name}' existe déjà")
        
        # 4. CHARGER LE JSON
        print(f"\n📂 Chargement du fichier {json_path}...")
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        orders_data = data.get('orders', [])
        print(f"✅ {len(orders_data):,} commandes chargées")
        
        # 5. PRÉPARER LES DONNÉES NORMALISÉES
        print(f"\n📦 Normalisation des données...")
        
        customers = {}
        orders = []
        order_lines = []
        products = {}
        
        for order in orders_data:
            # Extraire le client
            customer_id = order['customer']['customerId']
            if customer_id not in customers:
                customers[customer_id] = {
                    'customerId': customer_id,
                    'customerName': order['customer']['customerName'],
                    'segment': order['customer']['segment'],
                    'city': order['customer']['address']['city'],
                    'state': order['customer']['address']['state'],
                    'region': order['customer']['address']['region'],
                    'postalCode': order['customer']['address']['postalCode'],
                    'country': order['customer']['address']['country']
                }
            
            # Extraire la commande (sans les lines)
            orders.append({
                'orderId': order['orderId'],
                'customerId': customer_id,
                'orderDate': order['orderDate'],
                'shipDate': order['shipDate'],
                'shipMode': order['shipMode']
            })
            
            # Extraire les lignes de commande et produits
            for line in order['lines']:
                # Produit
                product_id = line['productId']
                if product_id not in products:
                    products[product_id] = {
                        'productId': product_id,
                        'productName': line['productName'],
                        'category': line['category'],
                        'subCategory': line['subCategory']
                    }
                
                # Ligne de commande
                order_lines.append({
                    'rowId': line['rowId'],
                    'orderId': order['orderId'],
                    'productId': product_id,
                    'quantity': line['quantity'],
                    'sales': line['sales'],
                    'discount': line['discount'],
                    'profit': line['profit']
                })
        
        print(f"✅ Normalisation terminée:")
        print(f"  - {len(customers)} clients uniques")
        print(f"  - {len(orders)} commandes")
        print(f"  - {len(order_lines)} lignes de commande")
        print(f"  - {len(products)} produits uniques")
        
        # 6. IMPORTER LES DONNÉES
        print(f"\n📥 Importation dans RethinkDB...")
        
        # Clients
        print("  ⏳ Import des clients...")
        r.table('customers').insert(list(customers.values()), conflict='replace').run(conn)
        print(f"  ✅ {len(customers)} clients importés")
        
        # Commandes
        print("  ⏳ Import des commandes...")
        batch_size = 100
        for i in range(0, len(orders), batch_size):
            batch = orders[i:i+batch_size]
            r.table('orders').insert(batch, conflict='replace').run(conn)
        print(f"  ✅ {len(orders)} commandes importées")
        
        # Lignes de commande
        print("  ⏳ Import des lignes de commande...")
        for i in range(0, len(order_lines), batch_size):
            batch = order_lines[i:i+batch_size]
            r.table('order_lines').insert(batch, conflict='replace').run(conn)
        print(f"  ✅ {len(order_lines)} lignes importées")
        
        # Produits
        print("  ⏳ Import des produits...")
        r.table('products').insert(list(products.values()), conflict='replace').run(conn)
        print(f"  ✅ {len(products)} produits importés")
        
        # 7. CRÉER LES INDEX
        print(f"\n🔍 Création des index...")
        
        indexes = {
            'customers': ['region', 'segment'],
            'orders': ['customerId', 'orderDate'],
            'order_lines': ['orderId', 'productId'],
            'products': ['category']
        }
        
        for table_name, index_list in indexes.items():
            for idx in index_list:
                try:
                    r.table(table_name).index_create(idx).run(conn)
                    print(f"  ✅ Index '{idx}' sur '{table_name}'")
                except r.errors.ReqlRuntimeError:
                    print(f"  ⚠️  Index '{idx}' existe déjà")
        
        # Attendre la construction des index
        for table_name in indexes.keys():
            r.table(table_name).index_wait().run(conn)
        
        # 8. VÉRIFICATION
        print(f"\n📊 Vérification des données...")
        
        for table_name, _ in tables:
            count = r.table(table_name).count().run(conn)
            print(f"  ✅ {table_name}: {count:,} enregistrements")
        
        # Statistiques business
        total_sales = r.table('order_lines').sum('sales').run(conn)
        total_profit = r.table('order_lines').sum('profit').run(conn)
        print(f"\n💰 Total ventes : ${total_sales:,.2f}")
        print(f"📈 Total profit : ${total_profit:,.2f}")
        
        conn.close()
        print(f"\n🎉 SUCCÈS ! Base de données normalisée créée avec 4 tables !")
        
    except FileNotFoundError:
        print(f"❌ Fichier {json_path} introuvable")
    except r.errors.ReqlDriverError:
        print("❌ Impossible de se connecter à RethinkDB")
    except Exception as e:
        print(f"❌ Erreur : {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    import_json_to_rethinkdb()