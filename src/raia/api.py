"""API da Raia: as rotas HTTP que o front usa."""

from flask_openapi3 import Info, OpenAPI

INFO = Info(title="Raia API", version="0.1.0")


def create_app():
    """Monta a aplicação com todas as rotas."""
    app = OpenAPI(__name__, info=INFO)

    @app.get("/health")
    def health():
        """Diz se a API está no ar."""
        return {"status": "ok"}

    return app
