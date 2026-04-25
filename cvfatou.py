import streamlit as st
#configuration de la page
st.set_page_config(page_title="cv - fatou ndiaye")
#titre
st.title("FATOU NDIAYE")

st.markdown("---")
st.write("technicienne superieur en  geomatique," "specialisee par systeme d'information geographie(SIG), analyse spatiale dessin plan cartographie ")


st.title("DIPLOMES")
st.write("**licence en art grahique et numerique A UNCHK**")
st.write("**BREVRET DE TECHNICIEN SUPERIEUR EN GEOMATIQUE AU CENTRE D'ENTREPRENEURIAT ET DEVELOPPEMENT TECHNIQUE LE G15**")
st.write("BACCALAUREAT A UNIVERSITE CHEIKH ANTA DIOP DAKAR")

# competence
st.header("competence")
st.markdown("""
- cartograhe
- SIG(QGIS, notions ARCGIS)
- analyse spatiale
- python(bases),streamlit
- topographie
- dessin plan
- teledections
""")
    
with st.sidebar:
    st.title("FATOU NDIAYE")
    st.write("**TECHNICIENNE SUPERIEUR EN GEOMATIQUE**")
    st.write("email:ndiayefasha869@gmail.com")
    st.write("Adresse:dakar/senegal")
    

# pied de page
st.markdown("---")
st.write(" 2026 - FATOU NDIAYE")
    