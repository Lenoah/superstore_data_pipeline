"""
Script de validation XML contre la DTD et XSD
Utilise les chemins définis dans config.settings ou accepte des chemins personnalisés
"""
from lxml import etree
from config.settings import XML_OUTPUT as DEFAULT_XML_OUTPUT, DTD_FILE as DEFAULT_DTD_FILE, XSD_FILE as DEFAULT_XSD_FILE

def validate_xml(xml_file=None, dtd_file=None):
    """
    Valide le fichier XML contre la DTD
    
    Args:
        xml_file (str, optional): Chemin du fichier XML. Si None, utilise settings.XML_OUTPUT
        dtd_file (str, optional): Chemin du fichier DTD. Si None, utilise settings.DTD_FILE
    """
    # Utiliser les paramètres fournis ou les valeurs par défaut
    xml_path = xml_file if xml_file is not None else DEFAULT_XML_OUTPUT
    dtd_path = dtd_file if dtd_file is not None else DEFAULT_DTD_FILE
    
    print("=" * 60)
    print("🔍 VALIDATION XML AVEC DTD")
    print("=" * 60)
    
    try:
        # Charger la DTD
        print(f"\n📄 Chargement de la DTD : {dtd_path}")
        with open(dtd_path, 'r', encoding='utf-8') as f:
            dtd = etree.DTD(f)
        print("✅ DTD chargée")
        
        # Charger le XML
        print(f"\n📄 Chargement du XML : {xml_path}")
        xml_doc = etree.parse(xml_path)
        print("✅ XML chargé")
        
        # Valider
        print("\n🔍 Validation en cours...")
        if dtd.validate(xml_doc):
            print("✅ LE XML EST VALIDE SELON LA DTD ! 🎉")
            return True
        else:
            print("❌ LE XML EST INVALIDE !")
            print("\n📋 Erreurs détectées :")
            for error in dtd.error_log:
                print(f"  - Ligne {error.line} : {error.message}")
            return False
            
    except FileNotFoundError as e:
        print(f"❌ Fichier introuvable : {e}")
        return False
    except Exception as e:
        print(f"❌ Erreur : {e}")
        import traceback
        traceback.print_exc()
        return False
    
    finally:
        print("\n" + "=" * 60)


def validate_xml_xsd(xml_file=None, xsd_file=None):
    """
    Valide le fichier XML contre le schéma XSD
    
    Args:
        xml_file (str, optional): Chemin du fichier XML. Si None, utilise settings.XML_OUTPUT
        xsd_file (str, optional): Chemin du fichier XSD. Si None, utilise settings.XSD_FILE
    """
    # Utiliser les paramètres fournis ou les valeurs par défaut
    xml_path = xml_file if xml_file is not None else DEFAULT_XML_OUTPUT
    xsd_path = xsd_file if xsd_file is not None else DEFAULT_XSD_FILE
    
    print("=" * 60)
    print("🔍 VALIDATION XML AVEC XSD")
    print("=" * 60)
    
    try:
        # 1. Charger le Schéma XSD
        # Contrairement à la DTD, on parse d'abord le fichier XSD comme un XML
        print(f"\n📄 Chargement du XSD : {xsd_path}")
        xsd_doc = etree.parse(xsd_path)
        xsd_schema = etree.XMLSchema(xsd_doc)
        print("✅ Schéma XSD chargé et compilé")
        
        # 2. Charger le XML de données
        print(f"\n📄 Chargement du XML : {xml_path}")
        xml_doc = etree.parse(xml_path)
        print("✅ XML chargé")
        
        # 3. Valider
        print("\n🔍 Validation en cours...")
        if xsd_schema.validate(xml_doc):
            print("✅ LE XML EST VALIDE SELON LE XSD ! 🎉")
            return True
        else:
            print("❌ LE XML EST INVALIDE !")
            print("\n📋 Erreurs détectées :")
            # xsd_schema.error_log contient les détails précis (type incorrect, format date, etc.)
            for error in xsd_schema.error_log:
                print(f"  - Ligne {error.line} : {error.message}")
            return False
            
    except FileNotFoundError as e:
        print(f"❌ Fichier introuvable : {e}")
        print("💡 Vérifie les chemins dans config/settings.py")
        return False
    except etree.XMLSyntaxError as e:
        print(f"❌ Erreur de syntaxe XML (fichier mal formé) : {e}")
        return False
    except Exception as e:
        print(f"❌ Erreur inattendue : {e}")
        import traceback
        traceback.print_exc()
        return False
    
    finally:
        print("\n" + "=" * 60)


if __name__ == "__main__":
    validate_xml()