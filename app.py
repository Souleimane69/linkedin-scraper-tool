import streamlit as st
import requests
import pandas as pd

# CONFIGURATION DE LA PAGE
st.set_page_config(page_title="Leads Extractor", layout="centered")

st.title("🎯 Générateur de Leads B2B")
st.markdown("Entrez vos critères pour extraire une liste d'entreprises ciblées.")

# 1. LE FORMULAIRE
with st.form("search_form"):
    col1, col2 = st.columns(2)
    with col1:
        keyword = st.text_input("Mot clé (Activité)", placeholder="ex: Agence Marketing")
    with col2:
        location = st.text_input("Ville / Pays", placeholder="ex: Paris")
    
    limit = st.slider("Nombre de résultats max", 10, 50, 20)
    
    # Bouton de validation
    submitted = st.form_submit_button("Lancer la recherche 🚀")

# 2. L'ACTION QUAND ON CLIQUE
if submitted:
    if not keyword or not location:
        st.error("Merci de remplir le mot clé et la ville.")
    else:
        st.info("🤖 Le robot travaille... Cela peut prendre quelques secondes.")
        
        # L'URL DE TON WEBHOOK N8N (Attention: Mets l'URL de Production, pas de Test !)
        # Remplace l'URL ci-dessous par la tienne :
        N8N_WEBHOOK_URL = "https://TON-N8N.com/webhook/..." 

        try:
            # Envoi des données à n8n
            response = requests.post(
                N8N_WEBHOOK_URL,
                json={
                    "keyword": keyword, 
                    "location": location, 
                    "limit": limit
                }
            )
            
            if response.status_code == 200:
                data = response.json()
                
                # Si on a des résultats
                if data:
                    st.success(f"{len(data)} entreprises trouvées !")
                    
                    # Création du Tableau
                    df = pd.DataFrame(data)
                    st.dataframe(df)
                    
                    # Bouton Télécharger CSV
                    csv = df.to_csv(index=False).encode('utf-8')
                    st.download_button(
                        label="📥 Télécharger en Excel (CSV)",
                        data=csv,
                        file_name='leads_export.csv',
                        mime='text/csv',
                    )
                else:
                    st.warning("Aucun résultat trouvé. Essayez une autre recherche.")
            else:
                st.error("Erreur de connexion avec le serveur.")
                
        except Exception as e:
            st.error(f"Une erreur s'est produite : {e}")