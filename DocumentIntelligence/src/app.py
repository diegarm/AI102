import streamlit as st
from services.blob_service import upload_blob
from services.credit_card_service import analyze_credit_card

def configure_interface():
    st.set_page_config(
        page_title="Document IA",
        page_icon=":shark",
        layout= "wide",
        initial_sidebar_state="expanded"
    )

    uploaded_file = st.file_uploader("Escolha o ficheiro",type=["png","jpg","jpeg"])

    if uploaded_file is not None:
        fileName = uploaded_file.name
        blob_url = upload_blob(uploaded_file,fileName)

        if blob_url:
            st.write(f"Arquivo enviado")
            credit_card_info = analyze_credit_card(blob_url)
            show_image_and_validation(blob_url,credit_card_info)
        else:
            st.write(f"Erro ao enviar")
    
def show_image_and_validation(blob_url,credit_card_info):
    st.image(blob_url, caption="Imagem enviada")
    st.write(credit_card_info)

    if credit_card_info and credit_card_info["card_number"]:
        st.markdown(f"<span style='color:green'>Cartão válido: {credit_card_info['card_name']}</span>", unsafe_allow_html=True)
        st.write(f"Nome do titular: {credit_card_info['card_name']}")
        st.write(f"Número: {credit_card_info['card_number']}")        
        st.write(f"Banco: {credit_card_info['bank_name']}")
        st.write(f"Data de Validade: {credit_card_info['expiry_date']}")
    else:
        st.markdown("<span style='color:red'>Cartão inválido ou não informado</span>", unsafe_allow_html=True)

if __name__ == "__main__":
    configure_interface()
