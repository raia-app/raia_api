# Raia API

[![ci](https://github.com/raia-app/raia_api/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/raia-app/raia_api/actions/workflows/ci.yml)

API do Raia, app para registrar treinos de natação em piscina, feita
em Flask com SQLite. O front está em
[raia_front](https://github.com/raia-app/raia_front).

## Como rodar

Requer Python 3.15 ou mais novo e Git.

1. Baixe o código e entre na pasta do projeto:

   ```
   git clone https://github.com/raia-app/raia_api.git
   cd raia_api
   ```

2. Crie um ambiente virtual, a pasta `.venv`, que guarda as
   bibliotecas só deste projeto, e ative-o:

   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```

   No Linux ou no macOS, o segundo comando é
   `source .venv/bin/activate`.

3. Instale a API e as ferramentas de desenvolvimento (pytest, ruff e
   pre-commit). O `-e` instala em modo editável: uma mudança no código
   vale sem instalar de novo.

   ```
   python -m pip install -e . --group dev
   ```

4. Ligue a API. Ela responde em http://127.0.0.1:5000 e, na primeira
   vez, cria o banco, o arquivo `raia.sqlite3`.

   ```
   python -m flask --app raia.api run
   ```

   Para começar com o banco vazio, desligue a API com Ctrl+C, apague
   o arquivo `raia.sqlite3` e ligue de novo.

5. Abra http://127.0.0.1:5000/openapi/swagger no navegador para ver e
   testar as rotas.

Para usar as telas do app, siga o README do
[raia_front](https://github.com/raia-app/raia_front) com a API ligada.

## Experimente

No Swagger, cada rota tem o botão **Try it out**: preencha os dados e
clique em **Execute** para ver a resposta.

Comece registrando este treino em `POST /workouts`:

```json
{
  "workout_date": "2026-12-01",
  "pool_length_in_meters": 25,
  "effort": "moderate",
  "sets": [
    {"stroke": "freestyle", "distance_in_meters": 400, "duration_in_seconds": 420},
    {"stroke": "backstroke", "distance_in_meters": 200}
  ]
}
```

A resposta é 201, com o `workout_id` do treino novo, a distância total
de 600 m e o ritmo de 105 segundos a cada 100 m, calculado só com a
série que tem tempo. Use esse `workout_id` nas rotas desta tabela:

| Rota | O que fazer | Resposta |
| --- | --- | --- |
| `GET /workouts` | Executar | 200, com o treino na lista |
| `GET /workouts/{workout_id}` | Usar o `workout_id` | 200, com o treino |
| `PUT /workouts/{workout_id}` | Mandar o treino com outra distância | 200, com a distância nova |
| `DELETE /workouts/{workout_id}` | Usar o `workout_id` | 204, sem corpo |
| `GET /workouts/{workout_id}` | Repetir depois de excluir | 404, "Treino não encontrado." |

Para ver as regras de negócio funcionando, mande em `POST /workouts` o
mesmo treino com uma mudança:

| Mudança | Resposta |
| --- | --- |
| `workout_date` com a data de amanhã | 400, "Não dá para registrar treino em data futura." |
| `duration_in_seconds` igual a `-300` | 400, "O tempo da série precisa ser maior que zero." |
| `sets` vazio: `[]` | 400, "O treino precisa de pelo menos uma série." |
| `distance_in_meters` igual a `"muito"` | 422, dados no formato errado |
| Uma série só, com 1510 m e tempo | 201, com `fits_pool: false` e `is_pace_estimated: true` |

## Testes e lint

Rode os testes, com o quanto do código eles cobrem:

```
python -m pytest --cov=raia
```

Confira o estilo do código e os erros mais comuns:

```
python -m ruff check .
```

## Regras de negócio

| Regra | Na API |
| --- | --- |
| O treino não pode ter data futura | Recusado com 400 |
| O treino tem pelo menos uma série | Recusado com 400 |
| A distância de cada série e o tamanho da piscina são maiores que zero | Recusado com 400 |
| O tempo de cada série é opcional, mas, quando informado, é maior que zero | Recusado com 400 |
| Uma distância que não fecha com o tamanho da piscina é aceita e sinalizada | `fits_pool: false` |
| O ritmo usa só as séries com tempo; sem nenhum tempo, não há ritmo | `pace_seconds_per_100_meters: null` |
| Com uma série só, o ritmo é estimado, porque o tempo total inclui os descansos | `is_pace_estimated: true` |
| A distância total e o ritmo são calculados a cada pedido, nunca guardados | — |

Os estilos são `freestyle`, `backstroke`, `breaststroke`, `butterfly`,
`drill` e `mixed`, e os esforços são `light`, `moderate` e `hard`.

## Arquitetura

O código fica em `src/raia/`, em três camadas. A API usa o
repositório e o domínio; o repositório usa o domínio; e o domínio não
depende de nenhuma das outras, nem do Flask, nem do SQL.

| Camada | Arquivos | Papel |
| --- | --- | --- |
| API | `api.py`, `schemas.py` | Recebe os pedidos HTTP, confere o formato e responde em JSON |
| Repositório | `repository.py`, `sqlite_repository.py` | Guarda e busca os treinos, em memória ou no SQLite |
| Domínio | `workout.py`, `pool.py`, `pace.py`, `enums.py`, `registration.py`, `clock.py` | As regras do treino, sem Flask e sem SQL |

## Pastas

```
raia_api/
├── src/raia/                  código da API, nas camadas da Arquitetura
├── tests/                     testes do pytest, um arquivo por módulo
│   └── conftest.py            fixtures compartilhadas pelos testes
├── docs/
│   └── data_model.md          modelo do banco
├── .github/workflows/ci.yml   pipeline: ruff e testes no Ubuntu e no Windows
├── .pre-commit-config.yaml    hooks que rodam antes de cada commit
├── CHANGELOG.md               mudanças de cada versão
└── pyproject.toml             versão, dependências e configuração do ruff e do pytest
```

## Decisões

| # | Decisão | Alternativa | Motivo |
| --- | --- | --- | --- |
| 1 | Relógio entregue à regra (`Clock`, `FixedClock`, `SystemClock`) | `date.today()` dentro da regra | Testes que não dependem do dia |
| 2 | Regra da data futura em `registration.py` | Validar no `Workout` | O treino só guarda regras que valem sempre |
| 3 | Dados acessados por um repositório | SQL nas rotas | SQL num lugar só e API testável sem banco |
| 4 | Repositório em memória antes do SQLite, com os mesmos testes | Ir direto ao SQLite | Os testes viram a especificação do SQLite |
| 5 | Contrato do repositório só com a segunda implementação | Contrato desde o início | Não criar antes de precisar |
| 6 | `workout_id` dado pelo repositório | Guardar o id fora do treino | Editar e excluir precisam da identidade |
| 7 | Ferramentas rodadas com `python -m` | Desligar o controle de aplicativos do Windows | Manter a segurança do Windows |
| 8 | Documentação prévia agora, completa na 1.0.0 | Documentar a cada PR | Foco no código até o MVP |
| 9 | SQL puro com `sqlite3` | ORM, como o SQLAlchemy | Praticar SQL; trocar depois só mexe no repositório |
| 10 | Erros tratados em `errorhandler` (400 e 404) | `try/except` em cada rota | Rotas curtas |
| 11 | Uma conexão SQLite para todas as threads | Uma conexão por pedido | Suficiente para um usuário |
| 12 | CORS aberto para qualquer origem | Só a origem do front | O front aberto do disco tem origem `null` |
| 13 | O educativo entra no ritmo, e não há rota de resumo do mês | Tirar o educativo do ritmo e criar uma rota de resumo | Nenhuma regra nova sem teste nesta versão |
| 14 | Hook `no-commit-to-branch` no pre-commit | Só o ruleset do GitHub | Pegar o erro antes do commit |
