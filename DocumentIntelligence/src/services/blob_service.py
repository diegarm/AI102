import os
import streamlit as st
from utils.Config import Config
from azure.storage.blob import BlobServiceClient


def upload_blob(file,file_name):
    try:
        if not Config.AZURE_STORAGE_CONNECTING_STRING or not Config.CONTAINER_NAME:
            st.error("Configuração do Azure Blob Storage ausente. Verifique o .env.")
            return None
        
        blob_service_client = BlobServiceClient.from_connection_string(Config.AZURE_STORAGE_CONNECTING_STRING)
        container_client = blob_service_client.get_container_client(Config.CONTAINER_NAME)
        blob_client = container_client.get_blob_client(file_name)
        blob_client.upload_blob(file, overwrite=True)
        return blob_client.url
    except Exception as ex:
        st.error(f"Erro ao enviar o arquivo para o Azure Blob Storage: {ex}")
        return None