from repository.usuario_repository import UsuarioRepository
from service.usuario_service import UsuarioService
from controller.usuario_controller import UsuarioController
from view.usuario_view_html import UsuarioViewHTML

def main():
    # Inicializa as camadas
    repository = UsuarioRepository()
    service = UsuarioService(repository)
    controller = UsuarioController(service)
    
    # Inicia a View que gera a página Web
    view = UsuarioViewHTML(controller)

    view.solicita_consulta()

if __name__ == "__main__":
    main()