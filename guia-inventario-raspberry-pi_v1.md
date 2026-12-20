# Primera pieza del proyecto Raspberry Pi Press: inventariar lo que ya tienes

Guía breve para usar `inventariar-raspberry-pi_v1.py`, el script que
comprueba qué números ya están en tu carpeta antes de descargar nada.
Es la comprobación previa que quedó escrita como obligatoria en el
capítulo 1 del curso.

## Qué hace y qué no hace

Hace esto, y solo esto:

- Recorre la carpeta que le digas y sus subcarpetas buscando PDF.
- Comprueba de forma básica que cada fichero parece un PDF completo
  (cabecera `%PDF-` y marca final `%%EOF`).
- Calcula la **huella SHA-256** de cada fichero: una cadena que cambia
  si cambia un solo byte. Sirve para reconocer copias exactas aunque
  tengan nombres distintos.
- Trata de identificar serie, número y fecha a partir del nombre del
  fichero y de las carpetas que lo contienen, marcando su confianza:
  **alta** (serie y número), **media** (solo serie) o **baja** (no se
  ha podido identificar; hay que confirmarlo a mano).
- Señala **duplicados exactos** (misma huella) y **posibles
  duplicados** (misma serie y número, huella distinta: puede ser una
  edición corregida).
- Escribe dos registros en la carpeta: `inventario-raspberry-pi.json`
  para que lo lea el futuro descargador e `inventario-raspberry-pi.md`
  para leerlo nosotros.

No descarga nada, no renombra, no mueve y **no borra** ningún fichero.
Si encuentra duplicados, los señala y decides tú.

> Ojo: la identificación se deduce del nombre. Un fichero llamado
> `revista.pdf` quedará con confianza baja aunque por dentro sea el
> número 173. Por eso el registro distingue lo identificado de lo
> pendiente de confirmar: el descargador solo dará por presente lo
> identificado con confianza y válido.

## Cómo usarlo

1. Pon en una carpeta los números que ya tienes, tal como estén y con
   el nombre que tengan. No hace falta renombrarlos antes.
2. Guarda el script donde quieras, por ejemplo en la carpeta del curso.
3. Abre una terminal y ejecuta, poniendo tu carpeta entre comillas:

   ```bash
   python3 inventariar-raspberry-pi_v1.py "/ruta/a/tu/carpeta"
   ```

   En Windows, si `python3` no responde, prueba con `py` en su lugar.
4. Al terminar verás cuántos PDF ha encontrado, cuántos son válidos y
   dónde ha dejado los dos registros.
5. Abre `inventario-raspberry-pi.md` y revisa tres cosas: los ficheros
   marcados como `sospechoso` o `no_es_pdf`, los de confianza baja y
   los posibles duplicados.

Si quieres que el registro se guarde en otra carpeta distinta de la
inventariada, añade `--salida "/otra/carpeta"`.

El script solo usa la biblioteca estándar de Python, así que no hay
que instalar nada. Si en tu equipo ya está instalado `pypdf`, lo
aprovecha para contar las páginas de cada PDF; si no, ese dato queda
como «sin contar» y el resto funciona igual.

## Qué me puedes pasar

Cuando lo ejecutes sobre tu carpeta real, pásame
`inventario-raspberry-pi.md` (o el `.json`). Con eso sabremos qué
números ya tienes, cuáles quedan sin identificar y qué tamaño ocupa
la colección, y podremos diseñar la siguiente pieza: comparar ese
registro con el catálogo oficial gratuito para descargar solo lo que
falte.

El informe solo guarda el nombre de la carpeta, no la ruta completa
de tu disco, así que se puede compartir sin enseñar tu estructura de
carpetas.

## Para saber más

- **Python Software Foundation**: documentación oficial de `hashlib`
  (huellas) y `pathlib` (rutas y carpetas), las dos piezas principales
  del script. <https://docs.python.org/3/library/hashlib.html> y
  <https://docs.python.org/3/library/pathlib.html>
- **NIST**: FIPS 180-4, el estándar que define SHA-256.
  <https://csrc.nist.gov/pubs/fips/180-4/upd1/final>
- **Raspberry Pi Press**: página oficial de la revista, donde se
  comprueba si el PDF de un número ya es gratuito para todo el mundo.
  <https://magazine.raspberrypi.com>
