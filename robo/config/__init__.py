import os
import math
from pathlib import Path
from dotenv import load_dotenv
 
 #diretorio raiz do robo
BASE_DIR = Path(__file__).resolve().parent.parent

#carrega variaveis de ambiente
load_dotenv(BASE_DIR / '.env')

#conversao de valores booleanos
def converter_bool(valor: str) -> bool:
    valor = valor.strip().lower()

    if valor in ['true', '1', 'yes']:
        return True

    if valor in ['false', '0', 'no']:
        return False

    raise ValueError(f"Valor booleano inválido: {valor}")

# configuracoes gerais
BOT_NAME = os.getenv('BOT_NAME', 'BotCF')
RA_ALUNO = os.getenv('RA_ALUNO', '')
MODO_PRODUCAO = converter_bool(os.getenv('MODO_PRODUCAO', 'false'))
MAX_RETRIES = int(os.getenv('MAX_RETRIES', '3'))
TIMEOUT_SEGUNDOS = float(os.getenv('TIMEOUT_SEGUNDOS', '10.0'))

#regras de negocio
LIMITE_ALCADA = float(os.getenv('LIMITE_ALCADA', '1000.00'))
LIMITE_MARKETING = float(os.getenv('LIMITE_MARKETING', '5000.00'))

#caminhos
DADOS_DIR = os.getenv('DADOS_DIR', 'dados')
SAIDA_DIR = os.getenv('SAIDA_DIR', 'saida')
ESTADO_DIR = os.getenv('ESTADO_DIR', 'estado')

#portal de fornecedores
PORTAL_BASE_URL = os.getenv('PORTAL_BASE_URL', 'http://localhost:8000')
PORTAL_USER = os.getenv('PORTAL_USER', '')
PORTAL_PASSWORD = os.getenv('PORTAL_PASSWORD', '')

#catalogo de preços
CATALOGO_URL = os.getenv('CATALOGO_URL', 'http://localhost:8000/catalogo/')

#API
API_BASE_URL = os.getenv('API_BASE_URL', 'http://localhost:8000')
API_TOKEN = os.getenv('API_TOKEN', '')

#configuracoes de email
SMTP_HOST = os.getenv('SMTP_HOST', 'localhost')
SMTP_PORT = int(os.getenv('SMTP_PORT', '587'))
SMTP_USER = os.getenv('SMTP_USER', '')
SMTP_PASSWORD = os.getenv('SMTP_PASSWORD', '')
EMAIL_REMETENTE = os.getenv('EMAIL_REMETENTE', '')
EMAIL_DESTINATARIO = os.getenv('EMAIL_DESTINATARIO', '')

#validacao de configuracoes
def validar_configuracoes() -> None:
    if MAX_RETRIES < 1:
        raise ValueError("MAX_RETRIES deve ser maior ou igual a 1.")

    if not math.isfinite(TIMEOUT_SEGUNDOS) or TIMEOUT_SEGUNDOS <= 0:
        raise ValueError("TIMEOUT_SEGUNDOS deve ser um número positivo")

    if not math.isfinite(LIMITE_ALCADA) or LIMITE_ALCADA < 0:
        raise ValueError("LIMITE_ALCADA deve ser um número positivo.")

    if not math.isfinite(LIMITE_MARKETING) or LIMITE_MARKETING < 0:
        raise ValueError("LIMITE_MARKETING deve ser um número positivo.")

    if not 1 <= SMTP_PORT <= 65535:
        raise ValueError("SMTP_PORT deve estar entre 1 e 65535.")

    #exibicao de configuracoes
def exibir_configuracoes() -> None:
        configuracoes = {
            "BOT_NAME": BOT_NAME,
            "RA_ALUNO": RA_ALUNO,
            "MODO_PRODUCAO": MODO_PRODUCAO,
            "MAX_RETRIES": MAX_RETRIES,
            "TIMEOUT_SEGUNDOS": TIMEOUT_SEGUNDOS,
            "LIMITE_ALCADA": LIMITE_ALCADA,
            "LIMITE_MARKETING": LIMITE_MARKETING,
            "DADOS_DIR": DADOS_DIR,
            "SAIDA_DIR": SAIDA_DIR,
            "ESTADO_DIR": ESTADO_DIR,
            "PORTAL_BASE_URL": PORTAL_BASE_URL,
            "PORTAL_USER": PORTAL_USER,
            "CATALOGO_URL": CATALOGO_URL,
            "API_BASE_URL": API_BASE_URL,
            "SMTP_HOST": SMTP_HOST,
            "SMTP_PORT": SMTP_PORT,
            "SMTP_USER": SMTP_USER,
            "EMAIL_REMETENTE": EMAIL_REMETENTE,
            "EMAIL_DESTINATARIO": EMAIL_DESTINATARIO,
        }

        dados_sensiveis = (
            "PORTAL_PASSWORD",
            "API_TOKEN",
            "SMTP_PASSWORD",
            "SMTP_USER",
            "EMAIL_REMETENTE",
            "EMAIL_DESTINATARIO",
            )
        print("\n=== Configurações do Robô ===\n")
        for nome, valor in configuracoes.items():
            if nome in dados_sensiveis:
                valor_exibido = "*****"
            else:
                valor_exibido = valor
            print(f"{nome}: {valor_exibido} ({type(valor)})")
