# El Mundo Pokémon — Guía para tu Proyecto OOP

## ¿Qué es Pokémon?

Pokémon (abreviatura de "Pocket Monsters") es una franquicia creada por **Satoshi Tajiri** en 1996 en Japón. La idea central es simple: en un mundo ficticio existen criaturas llamadas **Pokémon** que los humanos pueden capturar, entrenar y hacer combatir entre sí.

## Conceptos Clave (los que importan para OOP)

**Pokémon como criatura:** Cada Pokémon tiene atributos como nombre, tipo(s), nivel, puntos de vida (HP), ataque, defensa, velocidad, y un conjunto de movimientos/ataques que puede usar.

**Tipos elementales:** Cada Pokémon pertenece a uno o dos tipos (Fuego, Agua, Planta, Eléctrico, Tierra, Volador, etc.). Los tipos crean un sistema de **ventajas y desventajas** similar a piedra-papel-tijera. Por ejemplo: Agua le gana a Fuego, Fuego le gana a Planta, Planta le gana a Agua.

**Evolución:** Muchos Pokémon pueden evolucionar a formas más poderosas al alcanzar cierto nivel. Por ejemplo: Charmander → Charmeleon → Charizard. Es una cadena, no ramificación (en la mayoría de casos).

**Entrenador:** Es la persona que captura y entrena Pokémon. Puede cargar un equipo de hasta **6 Pokémon** y los usa en combates.

**Movimientos/Ataques:** Cada Pokémon puede aprender hasta 4 movimientos. Cada movimiento tiene tipo, poder, precisión y cantidad de usos (PP).

**Combate:** Es por turnos. Dos entrenadores enfrentan un Pokémon cada uno. En cada turno eligen un movimiento. El daño depende del ataque del atacante, la defensa del rival, el poder del movimiento y las ventajas/desventajas de tipo.

## ¿Cómo se mapea esto a OOP?

Esto es un resumen conceptual para que visualices las clases:

| Concepto | Clase potencial | Atributos clave | Comportamiento |
|---|---|---|---|
| Pokémon | `Pokemon` | nombre, tipo, nivel, hp, ataque, defensa | atacar(), recibir_daño(), evolucionar() |
| Movimiento | `Move` | nombre, tipo, poder, precisión, pp | usar() |
| Tipo | `Type` | nombre, ventajas, desventajas | es_efectivo_contra() |
| Entrenador | `Trainer` | nombre, equipo (lista de Pokémon) | elegir_pokemon(), usar_movimiento() |
| Combate | `Battle` | entrenador1, entrenador2 | iniciar(), turno(), calcular_daño() |

## Pokémon icónicos que puedes usar de ejemplo

- **Pikachu** — Tipo Eléctrico, el más famoso
- **Charmander** — Tipo Fuego, evoluciona a Charmeleon y luego Charizard
- **Squirtle** — Tipo Agua
- **Bulbasaur** — Tipo Planta/Veneno
- **Geodude** — Tipo Roca/Tierra

## Tabla simplificada de ventajas de tipo

```
Fuego    → fuerte contra Planta, débil contra Agua
Agua     → fuerte contra Fuego, débil contra Planta/Eléctrico
Planta   → fuerte contra Agua, débil contra Fuego
Eléctrico → fuerte contra Agua, débil contra Tierra
Tierra   → fuerte contra Eléctrico/Fuego, débil contra Agua/Planta
```

---

¿Quieres que empecemos a diseñar las clases del proyecto? Puedo ayudarte a definir la estructura completa con herencia, composición y el sistema de combate paso a paso.