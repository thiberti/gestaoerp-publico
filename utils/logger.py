from datetime import datetime
from flask import session, request
from utils.empresa import colecao_empresa

def registrar_log(acao, entidade, entidade_id=None, detalhes=None):
    """
    Registra uma ação no log da empresa.
    
    Parâmetros:
    - acao: str (ex: 'criou_cliente', 'editou_produto', 'pagou_venda')
    - entidade: str (ex: 'clientes', 'produtos', 'vendas')
    - entidade_id: str (opcional) - ID do documento afetado
    - detalhes: str (opcional) - Informações adicionais
    """
    try:
        log_data = {
            "usuario": session.get("user_id", "desconhecido"),
            "acao": acao,
            "entidade": entidade,
            "entidade_id": entidade_id or "",
            "detalhes": detalhes or "",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "ip": request.remote_addr or "0.0.0.0",
        }
        colecao_empresa("logs").add(log_data)
    except Exception as e:
        # Não deixar o log quebrar o sistema
        print(f"⚠️ Erro ao registrar log: {e}")