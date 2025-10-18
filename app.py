import streamlit as st
from dotenv import load_dotenv
from services.blob_services import upload_file_to_blob
from services.card_service import analyze_credit_card

# Carrega as variáveis de ambiente
load_dotenv()



def show_imagem_validation(blob_url, credit_card_info):
    st.image(blob_url, caption="Uploaded Image", width="stretch")
    st.write("Resultado da validação:") 

    if credit_card_info and credit_card_info.get("card_holder_name"):
        payment_network = credit_card_info.get("payment_network", "Cartão")
        st.markdown(f"<h1 style='color: green;'>Cartão Válido: {payment_network}</h1>", unsafe_allow_html=True)
        st.write(f"Nome do titular: {credit_card_info.get('card_holder_name', 'N/A')}")
        st.write(f"Número do cartão: {credit_card_info.get('card_number', 'N/A')}")
        st.write(f"Banco emissor: {credit_card_info.get('issuing_bank', 'N/A')}")
        st.write(f"Data de validade: {credit_card_info.get('expiration_date', 'N/A')}")
        st.write(f"CVV: {credit_card_info.get('card_verification_value', 'N/A')}")

        # Mostrar pontuações de confiança
        if credit_card_info.get("confidence_scores"):
            st.subheader("Pontuações de Confiança:")
            for field, score in credit_card_info["confidence_scores"].items():
                st.write(f"{field}: {score:.2%}")
    else:
        st.markdown("<h1 style='color: red;'>Cartão Inválido ou não detectado</h1>", unsafe_allow_html=True)


def main():
    st.title("Upload arquivo")
    uploaded_file = st.file_uploader("Upload a file", type=["jpg", "jpeg", "png"])

    if uploaded_file is not None:      
        st.success("File uploaded successfully!")

        st.write("File Details:")
        st.write(f"Filename: {uploaded_file.name}")
        file_name=uploaded_file.name

        blob_url=upload_file_to_blob(uploaded_file, file_name)

        if blob_url:
            st.write(f"Arquivo  {file_name} enviado para o Blob Storage com sucesso!")
            
            # Analisar o cartão de crédito
            st.write("Analisando cartão de crédito...")
            credit_card_info = analyze_credit_card(blob_url)
            
            show_imagem_validation(blob_url, credit_card_info)
        else:
            st.error(f"Erro ao enviar o arquivo {file_name} para o Blob Storage.")

if __name__ == "__main__":
    main()