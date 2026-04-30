import webbrowser
import os

class UsuarioViewHTML:
    def __init__(self, controller):
        self.controller = controller

    def solicita_consulta(self):
        print("=== Gerador de Perfil HTML ===")
        try:
            usuario_id = int(input("Informe o ID do usuário: "))
            resposta = self.controller.request_consulta(usuario_id)
            self.exibe_dados(resposta)
        except ValueError:
            print("Erro: O ID precisa ser um número inteiro.")

    def exibe_dados(self, resposta):
        nome_arquivo = "perfil_usuario.html"
        
        # Monta a página web com base na resposta
        if "erro" in resposta:
            conteudo_html = f"""
            <html>
            <head><title>Erro</title></head>
            <body style="font-family: Arial; text-align: center; margin-top: 50px;">
                <h2 style="color: red;">Erro na Consulta</h2>
                <p>{resposta['erro']}</p>
            </body>
            </html>
            """
        else:
            conteudo_html = f"""
            <html>
            <head><title>Perfil do Usuário</title></head>
            <body style="font-family: Arial; background-color: #f4f4f9; text-align: center; padding: 50px;">
                <div style="background: white; width: 300px; margin: auto; padding: 20px; border-radius: 10px; box-shadow: 0px 0px 10px #aaa;">
                    <h2 style="color: #333;">Card do Usuário</h2>
                    <hr>
                    <p><strong>ID:</strong> {resposta['id']}</p>
                    <p><strong>Nome:</strong> {resposta['nome']}</p>
                    <p><strong>Email:</strong> {resposta['email']}</p>
                </div>
            </body>
            </html>
            """
        
        # Cria o arquivo HTML
        with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
            arquivo.write(conteudo_html)
        
        print(f"Página gerada com sucesso! Abrindo {nome_arquivo} no navegador...")
        
        # Abre automaticamente o navegador
        caminho_absoluto = "file://" + os.path.realpath(nome_arquivo)
        webbrowser.open(caminho_absoluto)