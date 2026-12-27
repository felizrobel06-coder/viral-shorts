# Estado del experimento Koi Anime 2D

## Implementado en la rama aislada
- Renderer independiente Canvas 2D: `renderer.html`.
- Personajes originales dibujados por capas en estilo anime simplificado, con expresiones y cabello animado.
- Acciones temporizadas: lanzamiento visible de la toalla, secador, ráfagas de aire, cabello agitado, reacciones y subtítulos.
- Exportador Playwright + FFmpeg: `render.mjs`.
- Workflow independiente: `.github/workflows/koi-anime2d-test.yml`.
- Narración temporal en español con Edge TTS (voz masculina) para esta prueba.
- Salida piloto: 720x1280, 30 fps, 25 segundos.

## Límite conocido de esta primera prueba
Este es un prototipo de animación 2D dibujada por código, no una reproducción de la ilustración original ni un rig de recortes fiel a las hojas de personaje. Sirve para comprobar el montaje, las acciones y el movimiento. La fidelidad de los personajes y la calidad final deben evaluarse viendo el MP4; no se marca como aprobado de antemano.

## Criterios para aprobar
- La toalla se ve salir de la mano, cruzar la pantalla y golpear al chico.
- El secador aparece en la mano antes de encenderse.
- El aire y el cabello reaccionan mientras funciona el secador.
- Las expresiones y poses cambian; no basta con hacer zoom sobre una imagen.
- La toalla de la vecina permanece asegurada y no hay desnudez ni encuadres sexualizados.
- Voz, subtítulos y acción corresponden.

## Siguiente iteración si el piloto no alcanza la referencia
Reemplazar los dibujos vectoriales provisionales por sprites anime detallados derivados de las referencias, separados en capas articulables (cabeza, cabello, torso, brazos y piernas), conservando el mismo timeline y validador de acciones.
