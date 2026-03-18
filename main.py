"""
Main script avec interface CLI flexible
Permet d'exécuter seulement les étapes souhaitées
"""

import argparse
from db.create_database import create_database_if_not_exists
from db.connection import get_engine
from db.create_tables import create_tables
from db.insert_csv import insert_csv
from db.export_xml import export_xml
from db.validate_xml import validate_xml
from db.validate_xml import validate_xml_xsd
from db.xsl_to_html import generate_html_from_xslt
from db.xsl_to_json import generate_json_from_xslt
from db.import_to_rethinkdb import import_json_to_rethinkdb


def main():
    # Configuration du parser d'arguments
    parser = argparse.ArgumentParser(
        description='🚀 Pipeline CSV → SQL → XML - Superstore',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
        Exemples d'utilisation :
        python main.py --all                    # Exécuter toutes les étapes
        python main.py --create-db              # Créer seulement la base de données
        python main.py --create-tables          # Créer seulement les tables
        python main.py --import-csv             # Importer seulement le CSV
        python main.py --export-xml             # Exporter seulement en XML
        python main.py --validate-xml             # valider le XML contre la DTD
        python main.py --validate-xsd             # valider le XML contre la XSD
        python main.py --generate-html             # Générer le html à partir du xslt
        python main.py --generate-json             # Générer le json à partir du xslt
        python main.py --import-to-rethinkdb        # Importer le JSON dans RethinkDB
        python main.py --create-db --create-tables  # Créer DB + tables
        python main.py --import-csv --export-xml    # Import CSV + export XML
                """
    )
    
    # Définir les arguments
    parser.add_argument('--all', '-a',
                        action='store_true',
                        help='Exécuter toutes les étapes (DB → Tables → CSV → XML)')
    
    parser.add_argument('--create-db', '-d',
                        action='store_true',
                        help='Créer la base de données si elle n\'existe pas')
    
    parser.add_argument('--create-tables', '-t',
                        action='store_true',
                        help='Créer les tables dans la base de données')
    
    parser.add_argument('--import-csv', '-i',
                        action='store_true',
                        help='Importer les données depuis le CSV')
    
    parser.add_argument('--export-xml', '-x',
                        action='store_true',
                        help='Exporter les données en XML')

    parser.add_argument('--validate-xml', '-v',
                        action='store_true',
                        help='Valider le fichier XML contre la DTD')
    
    parser.add_argument('--generate-html', '-g',
                        action='store_true',
                        help='générer le fichier html à du xslt')
    
    parser.add_argument('--validate-xsd', '-w',
                        action='store_true',
                        help='Valider le fichier XML contre la XSD')
    
    parser.add_argument('--generate-json', '-j',
                        action='store_true',
                        help='générer le fichier json à du xslt')
    
    parser.add_argument('--import-to-rethinkdb', '-r',
                        action='store_true',
                        help='Importer le JSON dans RethinkDB')

    
    # Parser les arguments
    args = parser.parse_args()
    
    # Si aucun argument, afficher l'aide
    if not any(vars(args).values()):
        parser.print_help()
        return
    
    print("=" * 60)
    print("🚀 PIPELINE SUPERSTORE - CSV → SQL → XML")
    print("=" * 60)
    
    # Créer engine (nécessaire pour presque toutes les opérations)
    engine = None
    
    # Exécuter selon les arguments
    if args.all:
        print("\n📋 Mode : Exécution complète (toutes les étapes)\n")
        
        # 1. Créer DB
        print("🔧 Étape 1/9 : Création de la base de données...")
        create_database_if_not_exists()
        
        # 2. Créer engine
        print("\n🔌 Étape 2/9 : Connexion à la base de données...")
        engine = get_engine()
        
        # 3. Créer tables
        print("\n📝 Étape 3/9 : Création des tables...")
        create_tables(engine)
        
        # 4. Import CSV
        print("\n📂 Étape 4/9 : Import du fichier CSV...")
        insert_csv(engine)
        
        # 5. Export XML
        print("\n📤 Étape 5/9 : Export en XML...")
        export_xml()
        
        # 6. validation du XML
        print("\n📤 Étape 6/9 : Validation du XML avec DTD...")
        validate_xml()

        #7. généré le fichier html
        print("\n📤 Étape 7/9 : Génération du fichier html...")
        generate_html_from_xslt()

        #8. validation du XML avec XSD
        print("\n📤 Étape 8/9 : Validation du XML avec XSD...")
        validate_xml_xsd()

        #9. généré le fichier json
        print("\n📤 Étape 9/9 : Génération du fichier json...")
        generate_json_from_xslt()
        
    else:
        # Exécution sélective
        print("\n📋 Mode : Exécution sélective\n")
        
        # 1. Créer DB si demandé
        if args.create_db:
            print("🔧 Création de la base de données...")
            create_database_if_not_exists()
            print("✅ Base de données créée\n")
        
        # 2. Créer engine si nécessaire (pour tables, csv ou xml)
        if args.create_tables or args.import_csv or args.export_xml:
            print("🔌 Connexion à la base de données...")
            engine = get_engine()
            print("✅ Connecté\n")
        
        # 3. Créer tables si demandé
        if args.create_tables:
            print("📝 Création des tables...")
            create_tables(engine)
            print("✅ Tables créées\n")
        
        # 4. Import CSV si demandé
        if args.import_csv:
            print("📂 Import du fichier CSV...")
            insert_csv(engine)
            print("✅ CSV importé\n")
        
        # 5. Export XML si demandé
        if args.export_xml:
            print("📤 Export en XML...")
            export_xml()
            print("✅ XML exporté\n")
        
        # 6. Validation du XML
        if args.validate_xml:
            print("🔍 Validation du XML avec DTD...")
            validate_xml()
            print("✅ Validation terminée\n")
        
        #7. généré le fichier html
        if args.generate_html:
            print("🔍 Génération du html...")
            generate_html_from_xslt()
            print("✅ Génération terminée\n")
        
        #8. Validation du XML avec XSD
        if args.validate_xsd:
            print("🔍 Validation du XML avec XSD...")
            validate_xml_xsd()
            print("✅ Génération terminée\n")

        #9. généré le fichier json
        if args.generate_json:
            print("🔍 Génération du json...")
            generate_json_from_xslt()
            print("✅ Génération terminée\n")
        
        #10. Importer le JSON dans RethinkDB
        if args.import_to_rethinkdb:
            print("🔍 Importation du JSON dans RethinkDB...")
            import_json_to_rethinkdb()
            print("✅ Importation terminée\n")
    
    print("=" * 60)
    print("✅ PROCESSUS TERMINÉ AVEC SUCCÈS !")
    print("=" * 60)


if __name__ == "__main__":
    main()