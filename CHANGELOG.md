# Changelog

Mudanças importantes de cada versão. O formato segue o
[Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/), e as
versões seguem o [versionamento semântico](https://semver.org/lang/pt-BR/).

## [0.1.1] - 2026-12-16

### Removido

- A tabela de decisões do README.

## [0.1.0] - 2026-12-15

### Adicionado

- Rotas para registrar, listar, buscar, editar e excluir treinos, e uma
  rota de status da API.
- Registro de treinos pelo total ou por séries, com estilo, distância,
  esforço e tempo opcional.
- Recusa de treinos com data futura, sem séries ou com distância ou
  tempo menores ou iguais a zero.
- Cálculo da distância total e do ritmo a cada pedido, sem guardar os
  valores.
- Sinal para a distância que não fecha com o tamanho da piscina.
- Banco SQLite.
- Documentação das rotas no Swagger.
- Pipeline no GitHub Actions, com o ruff e os testes no Ubuntu e no
  Windows.

[0.1.1]: https://github.com/raia-app/raia_api/releases/tag/v0.1.1
[0.1.0]: https://github.com/raia-app/raia_api/releases/tag/v0.1.0
