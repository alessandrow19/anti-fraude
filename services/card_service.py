
from azure.core.credentials import AzureKeyCredential
from azure.ai.documentintelligence import DocumentIntelligenceClient
from utils.Config import Config

endpoint = Config.DOC_ENDPOINT
key = Config.DOC_KEY

document_intelligence_client  = DocumentIntelligenceClient(
    endpoint=endpoint, credential=AzureKeyCredential(key)
)



def analyze_credit_card(url_blob):
    """
    Analisa um cartão de crédito e retorna um objeto com os dados extraídos.
    
    :param url_blob: URL do blob da imagem do cartão
    :return: Dicionário com os dados do cartão ou None em caso de erro
    """
    try:
        # Formato correto para URL do blob
        analyze_request = {"urlSource": url_blob}
        
        poller = document_intelligence_client.begin_analyze_document(
            "prebuilt-creditCard", body=analyze_request
        )
        credits_cards = poller.result()

        # Objeto para armazenar os dados do cartão
        card_data = {
            "card_holder_name": None,
            "card_number": None,
            "card_verification_value": None,
            "expiration_date": None,
            "issuing_bank": None,
            "payment_network": None,
            "card_name": None,
            "is_valid": False,
            "confidence_scores": {}
        }

        for idx, document in enumerate(credits_cards.documents):
            # Nome do portador do cartão
            card_holder_name = document.fields.get("CardHolderName")
            if card_holder_name:
                card_data["card_holder_name"] = card_holder_name.value_string
                card_data["confidence_scores"]["card_holder_name"] = card_holder_name.confidence
            
            # Número do cartão
            card_number = document.fields.get("CardNumber")
            if card_number:
                card_data["card_number"] = card_number.value_string
                card_data["confidence_scores"]["card_number"] = card_number.confidence
            
            # CVV
            card_verification_value = document.fields.get("CardVerificationValue")
            if card_verification_value:
                card_data["card_verification_value"] = card_verification_value.value_string
                card_data["confidence_scores"]["card_verification_value"] = card_verification_value.confidence
            
            # Data de expiração
            expiration_date = document.fields.get("ExpirationDate")
            if expiration_date:
                card_data["expiration_date"] = expiration_date.value_string
                card_data["confidence_scores"]["expiration_date"] = expiration_date.confidence
            
            # Banco emissor
            issuing_bank = document.fields.get("IssuingBank")
            if issuing_bank:
                card_data["issuing_bank"] = issuing_bank.value_string
                card_data["bank_name"] = issuing_bank.value_string  # Alias para compatibilidade
                card_data["confidence_scores"]["issuing_bank"] = issuing_bank.confidence

            # Rede de pagamento
            payment_network = document.fields.get("PaymentNetwork")
            if payment_network:
                card_data["payment_network"] = payment_network.value_string
                card_data["card_name"] = payment_network.value_string  # Alias para compatibilidade
                card_data["confidence_scores"]["payment_network"] = payment_network.confidence

        # Validar se o cartão tem dados suficientes
        if card_data["card_number"] or card_data["card_holder_name"]:
            card_data["is_valid"] = True

        return card_data

    except Exception as e:
        print(f"Erro ao analisar cartão de crédito: {e}")
        return None
