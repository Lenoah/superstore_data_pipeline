import sys
import xml.etree.ElementTree as ET
from sqlalchemy import text
from db.connection import get_engine
from config.settings import XML_OUTPUT as DEFAULT_XML_OUTPUT  # ← Renommer

def export_xml(postgres_db=None, output_file=None):  # ← Ajouter output_file
    """
    Exporte les données PostgreSQL au format XML.

    Arguments :
        postgres_db (str, optionnel) : Nom de la base de données PostgreSQL. Si None, utilise settings.DB_NAME.
        output_file (str, optionnel) : Chemin du fichier XML de sortie. Si None, utilise settings.XML_OUTPUT.
    """
    # Utiliser output_file si fourni, sinon utiliser DEFAULT_XML_OUTPUT
    xml_output_path = output_file if output_file is not None else DEFAULT_XML_OUTPUT
    
    try:
        engine = get_engine(postgres_db=postgres_db)

        query = text("""
            SELECT 
                o.order_id,
                o.order_date,
                o.ship_date,
                o.ship_mode,
                
                c.customer_id,
                c.customer_name,
                c.segment,
                c.city,
                s.state,
                s.region,
                s.country,
                c.postal_code,

                lo.row_id,
                lo.product_id,
                lo.product_name,
                lo.quantity,
                lo.sales,
                lo.discount,
                lo.profit,

                sc.sub_category,
                cat.category

            FROM orders o
            JOIN client c ON c.customer_id = o.customer_id
            JOIN city ct ON ct.city = c.city AND ct.state = c.state
            JOIN state s ON s.state = c.state
            JOIN ligne_order lo ON lo.order_id = o.order_id
            JOIN product_sub_category psc ON psc.product_id = lo.product_id
                                         AND psc.product_name = lo.product_name
            JOIN sub_category sc ON sc.sub_category = psc.sub_category
            JOIN category cat ON cat.category = sc.category

            ORDER BY o.order_id, lo.row_id;
        """)

        with engine.connect() as conn:
            rows = conn.execute(query).fetchall()

        root = ET.Element("orders")

        current_order_id = None
        order_element = None
        lines_element = None

        for row in rows:
            if row.order_id != current_order_id:
                current_order_id = row.order_id

                order_element = ET.SubElement(root, "order", id=row.order_id)

                ET.SubElement(order_element, "order_date").text = str(row.order_date)
                ET.SubElement(order_element, "ship_date").text = str(row.ship_date)
                ET.SubElement(order_element, "ship_mode").text = row.ship_mode

                customer_el = ET.SubElement(order_element, "customer", id=row.customer_id)
                ET.SubElement(customer_el, "name").text = row.customer_name
                ET.SubElement(customer_el, "segment").text = row.segment

                address_el = ET.SubElement(customer_el, "address")
                ET.SubElement(address_el, "city").text = row.city
                ET.SubElement(address_el, "state").text = row.state
                ET.SubElement(address_el, "region").text = row.region
                ET.SubElement(address_el, "country").text = row.country
                ET.SubElement(address_el, "postal_code").text = row.postal_code

                lines_element = ET.SubElement(order_element, "lines")

            line_el = ET.SubElement(lines_element, "line", row_id=str(row.row_id))

            ET.SubElement(line_el, "product_id").text = row.product_id
            ET.SubElement(line_el, "product_name").text = row.product_name
            ET.SubElement(line_el, "category").text = row.category
            ET.SubElement(line_el, "sub_category").text = row.sub_category

            ET.SubElement(line_el, "quantity").text = str(row.quantity)
            ET.SubElement(line_el, "sales").text = str(row.sales)
            ET.SubElement(line_el, "discount").text = str(row.discount)
            ET.SubElement(line_el, "profit").text = str(row.profit)

        tree = ET.ElementTree(root)
        tree.write(xml_output_path, encoding="utf-8", xml_declaration=True)  # ← Utiliser xml_output_path

        print(f"📤 Export XML terminé → {xml_output_path}")

    except Exception as e:
        print(f"❌ Erreur export XML : {e}")
        sys.exit(1)