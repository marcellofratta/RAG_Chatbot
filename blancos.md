# Blancos
__Descripción__: Archivo para documentar momentos, situaciones y temas en los que me quede en blanco o representan un error grave a la hora de construir en producción.

__Blanco #1__
Subi la clave de la base de datos de Postgres a produccion, en vez de obtener la clave del .env. Corregi este error cambiando la imagen, los volumenes, la clave y obteniendo las env vars desde el ".env" con ${NOMBRE_VARIABLE}.
