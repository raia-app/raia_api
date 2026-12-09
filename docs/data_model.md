# Modelo de dados

Um treino tem uma ou mais séries. Valores calculados, como a distância
total e o ritmo, não são guardados.

```mermaid
erDiagram
    workouts ||--|{ workout_sets : "tem"
    workouts {
        INTEGER id PK
        TEXT workout_date "formato 2026-12-01"
        INTEGER pool_length_in_meters
        TEXT effort "light, moderate ou hard"
    }
    workout_sets {
        INTEGER id PK
        INTEGER workout_id FK
        INTEGER position "ordem da série no treino"
        TEXT stroke "freestyle, backstroke..."
        INTEGER distance_in_meters
        INTEGER duration_in_seconds "pode ficar vazio"
    }
```