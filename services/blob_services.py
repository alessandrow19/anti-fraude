import os

from azure.storage.blob import BlobClient

def upload_file_to_blob(file_obj, blob_name):
    """
    Faz upload de um arquivo para o Azure Blob Storage.

    :param file_obj: O objeto file do Streamlit ou caminho do arquivo.
    :param blob_name: O nome do blob no contêiner.
    """
    try:
        container_client = configure_blob_client(
            connection_string=os.getenv("STORAGE_CONECTION_STRING"),
            container_name=os.getenv("CONTAINER_NAME")
        )

        blob_client = container_client.get_blob_client(blob_name)

        # Se for um UploadedFile do Streamlit, usa getvalue()
        if hasattr(file_obj, 'getvalue'):
            data = file_obj.getvalue()
            blob_client.upload_blob(data, overwrite=True)
        # Se for um caminho de arquivo, abre normalmente
        else:
            with open(file_obj, "rb") as data:
                blob_client.upload_blob(data, overwrite=True)
        
        return blob_client.url
    except Exception as e:
        print(f"Erro ao fazer upload: {e}")
        return None

    


def configure_blob_client(connection_string, container_name):
    """
    Configura o cliente do Azure Blob Storage.

    :param connection_string: A string de conexão para a conta de armazenamento.
    :param container_name: O nome do contêiner no Blob Storage.
    :return: O objeto ContainerClient configurado.
    """
    from azure.storage.blob import ContainerClient

    container_client = ContainerClient.from_connection_string(
        conn_str=connection_string,
        container_name=container_name
    )
    return container_client