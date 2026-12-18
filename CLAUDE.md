# Viaje por Asia 2027 — instrucciones para Claude

Nico y su pareja se van unos once meses por Asia, del 21 de enero al 20 de diciembre de 2027. Este repo guarda la documentación del viaje y es la fuente de la verdad. Todo está en español.

## Cómo trabajar

- **Recomendaciones directas y sinceras.** Si un consejo anterior estaba mal, se dice explícitamente.
- **El presupuesto orienta**, no es un límite rígido.
- **El plan de respaldo no se toca** (`docs/viaje-asia.html`) salvo que Nico lo pida.
- **Lo de la pareja no va en las listas de Nico.** Ella tiene su propia lista de equipaje. Lo compartido, como la mosquitera, sí puede ir.
- **Después de cada cambio:** commit y push, y además mandarle a Nico el archivo cambiado (SendUserFile) para que lo vea en el móvil.
- **Antes de dar un dato que cambia con el tiempo** (visados, horarios, precios), se busca. Los documentos llevan la fecha en que se comprobó cada cosa.

## Qué hay en el repo

| Archivo | Qué es |
|---|---|
| `docs/viaje-asia-wh.html` | **Plan principal**, con la working holiday de Japón. Etapas, mapas, presupuesto por tramo, vuelos y lo que queda abierto |
| `docs/viaje-asia.html` | Plan de respaldo, sin working holiday. No tocar |
| `docs/planes-b.html` | Alternativas por país si algo falla |
| `docs/visados.html` | Visados y trámites por país, con calendario |
| `docs/vacunas.html` | Vacunas y salud |
| `docs/working-holiday.html` | La cita de la working holiday de Japón (23 dic 2026) |
| `docs/moto.html` | Motos por país, permisos, seguro |
| `docs/voluntariados.html` | Voluntariados y granjas |
| `docs/equipaje.html` | Lista de equipaje de Nico, con filtros |
| `tramites/` | Documentos en inglés para subir a los visados, con su HTML de origen. El PDF se saca con Playwright y Edge (`channel="msedge"`). Nada con datos de identidad |
| `presupuesto-asia.xlsx` | Presupuesto de los dos |
| `scripts/sort_equipaje.py` | Ordena y renumera la lista de equipaje |
| `archivo/` | Material antiguo: el primer itinerario y el script que generó el plan WH desde el de respaldo. Ya no se usan |
| `notas/seguro.md` | El seguro: la decisión (True Traveller + Extreme), qué cubre y qué no, el seguro de moto aparte y lo descartado |
| `notas/telefono-y-dinero.md` | Móvil, número español (Digi), datos por país, cuentas y tarjetas, cajeros por país, suscripciones y el bloque de enero de Vodafone |
| `notas/contexto.md` | Cómo viajamos, ella, él, la gente en el camino, la casa mientras estamos fuera y lo que queda sin decidir |
| `notas/historia.md` | Cómo ha ido cambiando el plan y qué se descartó |
| `externos/` | Copias en markdown de los dos Claude Docs (tareas y Reyes). El que vale es el Doc |

Los HTML son autocontenidos: estilos y scripts en el mismo archivo, sin enlaces entre ellos.

## Rutina para editar los HTML

- Se editan con scripts de Python: `assert s.count(old) == 1` antes de cada reemplazo, y después se comprueba que las etiquetas (`div`, `p`, `section`, `svg`, `g`, `figure`) siguen cuadrando.
- Los mapas son SVG esquemáticos a mano. Después de tocarlos, se renderizan con Playwright y se miran.

### Lista de equipaje (`docs/equipaje.html`)

- Cada fila: `<tr><td class="num">N</td><td class="it"><b>Nombre</b><span>nota</span></td><td class="st"><span class="tag CLASE">ETIQUETA</span></td></tr>`
- Etiquetas: `t-no` = **Tengo**; `t-si` = **Comprar / Preparar / Probar / Médica** (antes de salir); `t-alli` = el nombre del sitio donde se compra por el camino (**Japón**, **Filipinas**…).
- **Orden dentro de cada apartado:** Tengo → comprar antes de salir → comprar por el camino. Después de cualquier cambio: `python3 scripts/sort_equipaje.py`, que ordena (de forma estable) y renumera.
- Los contadores de los encabezados (`DORMIR · 5`) son unidades, no filas: se actualizan a mano.
- Lo que Nico ya ha comprado pasa a **Tengo**, no a "comprado".

## Fuera del repo

- **El plan principal está publicado como página pública**: https://claude.ai/artifact/S8C9qAuzRqf3b7q1WyLEHg (artefacto `cb758bb3-8ab1-4d72-b78c-78ab4a189833`, compartido con todo el que tenga el enlace). **Cada vez que cambie `docs/viaje-asia-wh.html`, se republica** con `publish_files` para que la página no se quede atrás. En una página pública no van datos personales de más (exámenes, dinero de cada uno, etc.).

- **Lista de tareas antes del viaje**: Claude Doc "Antes del viaje — tareas por fecha", https://claude.ai/artifact/PJfrhtHeKNZrm9FZHQE6Hr (project `b4a0a41d-808a-469c-af58-e995d5bd2efd`, nodo `fcd2b976-17cc`).
- **Lista de Reyes** (regalos para el viaje): Claude Doc, https://claude.ai/artifact/TTMxrCeemuB1o9R6ecHBTU (project `d63bdcad-ca18-4009-9dce-ec246b5f5477`, archivo `8658c7fe-46df`, nodo `9c3940fc-8fa7`). El PDF se exporta del doc en A4.
- **No se suben al repo** documentos con números de pasaporte u otros datos de identidad, como las tarjetas de llegada de China o los resguardos de visados. Nico los guarda en `documentacion_personal/`, que está en `.gitignore`.
- **Al cambiar uno de los Docs**, rehacer su copia en `externos/` (exportar a markdown y guardar con la cabecera).

## El plan principal, en corto

Filipinas 23 ene–7 mar · Taiwán 7–22 mar · Japón 22 mar–15 jun (entrada por Okinawa; granja en Yamanashi 17 abr–13 may; voluntariado en Hokkaido 28 may–3 jun y luego en coche) · Mongolia 16 jun–15 jul (motos, Naadam; **el tren a China sale la noche del 14** para salir el día 30 de la exención) · China, Gansu y Qinghai 15 jul–14 ago (exención de 30 días, prorrogada hasta el 31 dic 2028) · Borneo/Sabah 15 ago–8 sep · Vietnam norte 9 sep–10 oct (dos 50 cc) · Yunnan 11 oct–9 nov (la última semana en Pu'er, por el café) · Tailandia 10 nov–20 dic.

## Pendiente de redactar

- **Working holiday: revisar los borradores.** El anexo C y las dos cartas de motivación están hechos, en español y en inglés, en `documentacion_personal/visa_japon/`, fuera del repo, junto con la chuleta del anexo A, los datos del CV de Nico y la guía de la cita. Se regeneran con `_fuentes/generar.py`. Falta que los revisen y que Paula rellene los huecos de su carta. La cita es el 23 de diciembre.
- **El correo a HC Travel** para el seguro de moto (ver `notas/seguro.md`).
