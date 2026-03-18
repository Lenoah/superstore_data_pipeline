from lxml import etree
from config.settings import HTML_OUTPUT as DEFAULT_HTML_OUTPUT, XSL_FILE as DEFAULT_XSL_FILE, XML_OUTPUT as DEFAULT_XML_OUTPUT

def generate_html_from_xslt(xml_file=None, xsl_file=None, html_output=None):
    # Utiliser les paramètres fournis ou les valeurs par défaut
    xml_path = xml_file if xml_file is not None else DEFAULT_XML_OUTPUT
    xsl_path = xsl_file if xsl_file is not None else DEFAULT_XSL_FILE
    html_path = html_output if html_output is not None else DEFAULT_HTML_OUTPUT
    
    try:
        # Charger le XML
        xml_tree = etree.parse(xml_path)

        # Charger le XSLT
        xslt_tree = etree.parse(xsl_path)

        # Créer le transformateur XSLT
        transform = etree.XSLT(xslt_tree)

        # Appliquer la transformation
        result_tree = transform(xml_tree)

        # Écrire le HTML final
        with open(html_path, "wb") as f:
            f.write(etree.tostring(result_tree, pretty_print=True))

        print("✅ Fichier HTML généré avec succès !")

    except Exception as e:
        print("❌ Erreur génération HTML :", e)