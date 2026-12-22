# Sonilandia 🎵

Juegos de **conciencia fonológica** en español para niños y niñas (aprox. 4–8 años), pensados para trabajar en consulta y en casa.

Es una **aplicación web instalable (PWA)**:
- **iPhone / iPad**: abre el enlace en **Safari** → botón **Compartir** → **«Añadir a pantalla de inicio»**. Se abre a pantalla completa, como una app.
- **Android / ordenador (Chrome, Edge)**: aparece el botón «Instalar Sonilandia» o el icono de instalar en la barra de direcciones.
- **Cualquier ordenador**: también se puede usar directamente desde el navegador.
- Funciona **sin conexión** después de la primera visita.

## Juegos (de más fácil a más difícil)

| Juego | Habilidad |
|---|---|
| 🎶 Rimas | Identificar palabras que riman |
| 👏 Palmadas | Segmentación silábica (contar sílabas) |
| 🧩 Junta trocitos | Síntesis silábica (unir sílabas) |
| 🚂 Primera sílaba | Identificación de la sílaba inicial |
| 🐝 Primer sonido | Identificación del fonema inicial |
| 🔤 Cuenta sonidos | Segmentación fonémica |

Cada juego tiene 3 niveles que se ajustan solos (sube con ≥ 80 % de aciertos y baja con < 50 %), o se pueden fijar a mano.

## Zona de adultos (⚙️, protegida con una multiplicación)
- Voz, velocidad, número de preguntas, mostrar las palabras escritas o no.
- Progreso por niño/a y por juego, últimas partidas y palabras que han costado.
- Exportar resultados a CSV (se abre en Excel).

## Privacidad
No hay servidor ni cuentas: **todos los datos se guardan solo en el dispositivo** (localStorage). No se recogen datos de los menores.

## Publicar en GitHub Pages
1. Sube estos archivos a un repositorio de GitHub.
2. *Settings → Pages → Branch: `main` / root → Save*.
3. La app quedará en `https://<usuario>.github.io/<repositorio>/`.

Al publicar cambios, sube la versión de `CACHE` en `sw.js` para que los dispositivos instalados se actualicen.

## Estructura
- `index.html` — toda la app (HTML + CSS + JS, sin dependencias).
- `manifest.json`, `sw.js`, `icons/` — instalación y modo sin conexión.
