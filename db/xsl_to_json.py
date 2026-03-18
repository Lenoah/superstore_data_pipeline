from lxml import etree
from config.settings import JSON_OUTPUT as DEFAULT_JSON_OUTPUT, XSL_JSON_FILE as DEFAULT_XSL_JSON_FILE, XML_OUTPUT as DEFAULT_XML_OUTPUT
import json
import re

def generate_json_from_xslt(xml_file=None, xsl_file=None, json_output=None):
    # Utiliser les paramètres fournis ou les valeurs par défaut
    xml_path = xml_file if xml_file is not None else DEFAULT_XML_OUTPUT
    xsl_path = xsl_file if xsl_file is not None else DEFAULT_XSL_JSON_FILE
    json_path = json_output if json_output is not None else DEFAULT_JSON_OUTPUT
    
    try:
        # Charger le XML
        print("📂 Chargement du fichier XML...")
        xml_tree = etree.parse(xml_path)

        # Charger le XSLT pour JSON
        print("📂 Chargement du fichier XSLT...")
        xslt_tree = etree.parse(xsl_path)

        # Créer le transformateur XSLT
        transform = etree.XSLT(xslt_tree)

        # Appliquer la transformation
        print("🔄 Transformation en cours...")
        result_tree = transform(xml_tree)

        # Convertir en string
        json_str = str(result_tree)
        
        # Nettoyer les espaces multiples et lignes vides
        json_str = re.sub(r'\n\s*\n', '\n', json_str)
        json_str = json_str.strip()

        # Afficher un aperçu pour debug
        print("\n📝 Aperçu du JSON généré (200 premiers caractères):")
        print(json_str[:200] + "...")
        
        # Valider que c'est du JSON valide
        print("\n✅ Validation du JSON...")
        json_data = json.loads(json_str)

        # Écrire le JSON final (formaté)
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(json_data, f, indent=2, ensure_ascii=False)

        print(f"\n✅ Fichier JSON généré avec succès : {json_path}")
        print(f"📊 Nombre de commandes : {len(json_data.get('orders', []))}")
        
        # Calculer la taille du fichier
        import os
        size = os.path.getsize(json_path)
        print(f"📦 Taille du fichier : {size:,} octets ({size/1024:.2f} KB)")

    except json.JSONDecodeError as e:
        print(f"\n❌ Erreur de parsing JSON à la ligne {e.lineno}, colonne {e.colno}")
        print(f"Message : {e.msg}")
        
        # Afficher la zone problématique
        lines = json_str.split('\n')
        if e.lineno <= len(lines):
            print(f"\n🔍 Ligne problématique ({e.lineno}) :")
            start = max(0, e.lineno - 3)
            end = min(len(lines), e.lineno + 2)
            for i in range(start, end):
                marker = ">>> " if i == e.lineno - 1 else "    "
                print(f"{marker}{i+1}: {lines[i]}")
        
        # Sauvegarder quand même le résultat brut pour debug
        debug_file = json_path.replace('.json', '_debug.txt')
        with open(debug_file, "w", encoding="utf-8") as f:
            f.write(json_str)
        print(f"\n⚠️ Résultat brut sauvegardé dans {debug_file} pour analyse")
    
    except Exception as e:
        print(f"\n❌ Erreur génération JSON : {type(e).__name__}")
        print(f"Message : {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    generate_json_from_xslt()