"""
AVISO DE SEGURANÇA:
Este arquivo contém vulnerabilidades intencionais típicas de APIs e pipelines
de dados em Python (exposição de segredos/PII em logs, falha de controle de
acesso e desserialização insegura). Uso estritamente educacional em laboratório
local com dados fictícios. Nunca utilize este padrão em produção.
"""

import logging
import pickle

logging.basicConfig(level=logging.INFO)

CHAVE_API_INTERNA = "chave_ficticia_super_secreta_998877"

BASE_CLIENTES_FICTICIOS = {
    101: {
        "nome": "Usuario Teste Um",
        "cpf": "000.000.000-01",
        "email": "teste1@laboratorio.local",
        "score_credito": 780,
    },
    102: {
        "nome": "Usuario Teste Dois",
        "cpf": "000.000.000-02",
        "email": "teste2@laboratorio.local",
        "score_credito": 640,
    },
}


def consultar_perfil_cliente(id_cliente, token_recebido):
    """
    Simula um endpoint de consulta de dados cadastrais.
    Falhas intencionais:
    1. Registra token e dados pessoais (PII) em texto claro nos logs.
    2. Não valida autorização por dono do recurso (risco de IDOR/BOLA).
    """
    logging.info(
        "Consulta recebida | id_cliente=%s | token=%s | chave_interna=%s",
        id_cliente,
        token_recebido,
        CHAVE_API_INTERNA,
    )

    registro = BASE_CLIENTES_FICTICIOS.get(id_cliente)
    if registro is None:
        return {"erro": "Cliente não encontrado"}

    logging.info("Dados retornados no endpoint: %s", registro)
    return registro


def carregar_modelo_externo(bytes_arquivo_enviado):
    """
    Simula o carregamento de um artefato/modelo enviado por usuário.
    Falha intencional: desserialização direta com pickle de origem não confiável.
    """
    modelo = pickle.loads(bytes_arquivo_enviado)
    return modelo