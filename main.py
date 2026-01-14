import os
import time
import random
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from pyvirtualdisplay import Display
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

# --- CONFIGURATION (VIA VARIABLES D'ENVIRONNEMENT) ---
# Ces variables sont définies dans le Planificateur de tâches du Synology
EMAIL_EMETTEUR = os.getenv("EMAIL_USER")
EMAIL_MOT_DE_PASSE = os.getenv("EMAIL_PASS")
EMAIL_DESTINATAIRE = os.getenv("EMAIL_DEST")

URL_TRAJET = "https://www.blablacar.fr/search?fn=Paris%2C+France&tn=Rome%2C+Ville+m%C3%A9tropolitaine+de+Rome+Capitale%2C+Italie&db=2026-02-14&seats=1&search_origin=HOME&from_place_id=eyJpIjoiQ2hJSkQ3ZmlCaDl1NWtjUllKU01hTU9DQ3dRIiwicCI6MSwidiI6MSwidCI6WzRdfQ%3D%3D&to_place_id=eyJpIjoiQ2hJSnU0NlMtWlpoTHhNUk9HNWxrd1ozRDdrIiwicCI6MSwidiI6MSwidCI6WzRdfQ%3D%3D&p0%5Bac%5D=adult"

def verifier_trajets():
    print("🤖 Démarrage Version GRAND ANGLE (NAS)...")
    
    # Écran virtuel pour tromper BlaBlaCar
    display = Display(visible=0, size=(1920, 1080))
    display.start()

    options = uc.ChromeOptions()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--start-maximized")
    options.add_argument("--lang=fr-FR")

    driver = uc.Chrome(options=options)
    
    infos_brutes = []

    try:
        driver.get(URL_TRAJET)
        # Pause humaine aléatoire
        time.sleep(random.uniform(10, 15))

        # Gestion Cookies (Tentative)
        try:
            driver.find_element(By.ID, "didomi-notice-agree-button").click()
            time.sleep(2)
        except:
            pass

        # Scroll vers le bas pour charger les éléments
        driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.PAGE_DOWN)
        time.sleep(2)

        # On récupère tout le texte brut de la page
        full_text = driver.find_element(By.TAG_NAME, 'body').text
        lignes = full_text.split('\n')
        
        print(f"Analyse de {len(lignes)} lignes...")

        # On parcourt le texte pour repérer les prix
        for i, ligne in enumerate(lignes):
            if "€" in ligne:
                # STRATÉGIE GRAND ANGLE : 
                # On capture 4 lignes avant et 5 lignes après le prix pour avoir le contexte complet
                debut = max(0, i - 4)
                fin = min(len(lignes), i + 6)
                
                # On extrait ce bloc de lignes
                bloc_raw = lignes[debut:fin]
                
                # Nettoyage et mise en forme
                bloc_propre = []
                for l in bloc_raw:
                    txt = l.strip()
                    if len(txt) > 0:
                        if txt == ligne.strip():
                            bloc_propre.append(f"👉 PRIX : {txt}")
                        else:
                            bloc_propre.append(txt)
                
                # On assemble en une seule phrase avec des séparateurs
                paragraphe = " | ".join(bloc_propre)
                
                # Filtre pour éviter les faux positifs (menus, bas de page...)
                if len(paragraphe) < 400 and paragraphe not in infos_brutes:
                    infos_brutes.append(paragraphe)

        if len(infos_brutes) > 0:
            print(f"✅ {len(infos_brutes)} trajets complets trouvés.")
            envoyer_email(infos_brutes)
        else:
            print("Rien trouvé (Pas de symbole € ou page vide).")

    except Exception as e:
        print(f"Erreur : {e}")
    finally:
        driver.quit()
        display.stop()

def envoyer_email(liste_infos):
    msg = MIMEMultipart()
    msg['From'] = EMAIL_EMETTEUR
    msg['To'] = EMAIL_DESTINATAIRE
    msg['Subject'] = f"BlaBlaCar : {len(liste_infos)} Annonces (Détails Complets)"

    corps_message = "Voici les détails complets (Départ | Arrivée | Prix | Conducteur) :\n\n"
    for i, info in enumerate(liste_infos):
        corps_message += f"🚗 Trajet #{i+1} :\n{info}\n\n"
    
    corps_message += f"----------------\nRéserver ici : {URL_TRAJET}"

    msg.attach(MIMEText(corps_message, 'plain', 'utf-8'))

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(EMAIL_EMETTEUR, EMAIL_MOT_DE_PASSE)
        server.sendmail(EMAIL_EMETTEUR, EMAIL_DESTINATAIRE, msg.as_string())
        server.quit()
        print("✉️ Email envoyé.")
    except Exception as e:
        print(f"Erreur mail : {e}")

if __name__ == "__main__":
    verifier_trajets()