"""
Arquivo principal para executar a aplicação Flask
"""
from app import create_app
import os

# Criar a aplicação
app = create_app()

if __name__ == '__main__':
    # Porta dinâmica para Render
    port = int(os.environ.get('PORT', 5000))
    debug_mode = os.environ.get('FLASK_DEBUG', '0') == '1'
    # 127.0.0.1: só este computador abre o sistema; ninguém da rede consegue acessar.
    app.run(host='127.0.0.1', port=port, debug=debug_mode)

    # Para testar no celular (na mesma rede Wi-Fi): comente o app.run de cima, descomente este
    # e abra http://<IP do computador>:5000 no celular. Só em rede de confiança e com o
    # FLASK_DEBUG desligado (as páginas de erro do debug mostram o código do sistema a quem
    # acessar). Depois do teste, volte para o de cima.
    # app.run(host='0.0.0.0', port=port, debug=debug_mode)