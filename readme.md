

## Contrato REST

| Método | Ruta | Propósito |
| --- | --- | --- |
| GET | `/` | Redirige a donde debe redirigir en cada caso |
| GET | `/game` | Carga blackjack.html, osea el juego.|
| POST | `/game/draw` | Coger carta |
| POST | `/game/stand` | Plantarse en el juego|
| GET o POST| `/game/new` | Empezar una nueva partida |
| GET | `/register` | Coger register.html, cargar todo para crear cuenta |
| POST | `/register` | Crear cuenta con el resultado del formulario |
| GET | `/inicionSesiada` | Coger inicionSesiada.html, carga todo para iniciar sesión |
| POST | `/inicionSesiada` | Buscar si existe la cuenta, e iniciarla |
| POST | `/export` | exporta las estadísticas |
| POST | `/delete` | elimina la cuenta actual |
| GET | `/leaderboard` | Coger leaderboard.html |
