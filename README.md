# Ferrazzi - Extensión de Búsqueda en eCommerce (Odoo 17)

## Objetivo

Extender la funcionalidad del buscador del eCommerce (`/shop`) en Odoo 17 para que, además de los campos estándar, también contemple los siguientes campos del producto:

- `aplicacion`
- `x_studio_cross`

Esto permite mejorar la búsqueda de productos desde el sitio web cuando el usuario ingresa términos que actualmente no son contemplados por la búsqueda estándar.

---

## Caso funcional

Actualmente, la barra de búsqueda del shop busca por los campos estándar definidos por Odoo para el eCommerce.

La necesidad planteada es que el buscador también permita encontrar productos a partir de información cargada en los siguientes campos de la ficha de producto:

- `aplicacion`
- `x_studio_cross`

### Referencias visuales

#### Barra de búsqueda actual
![Barra de búsqueda actual](img/search_bar.png)

#### Campos del producto a contemplar en la búsqueda
![Campos aplicacion y cross](img/campos_interes.png)

---

## Alcance técnico

La solución propuesta consiste en un módulo custom que:

- hereda el modelo `product.template`
- sobrescribe el método `_search_get_detail()` utilizado por `website_sale`
- amplía los campos considerados en la búsqueda del eCommerce
- valida previamente la existencia de los campos para evitar errores en caso de diferencias entre entornos

No se modifican:

- vistas
- controladores
- templates

Esto busca mantener una implementación de bajo impacto y fácil validación.

---

## Lógica implementada

La lógica agrega los campos `aplicacion` y `x_studio_cross` al detalle de búsqueda del eCommerce.

Para cada campo:

- se verifica que exista en el modelo `product.template`
- si existe, se incorpora a:
  - `search_fields`
  - `fetch_fields`
  - `mapping`

De esta manera, la búsqueda puede contemplar esos valores sin romper en entornos donde alguno de los campos no esté disponible o tenga otro nombre técnico.

---

## Archivos incluidos

El desarrollo entregado incluye:

- código del módulo custom
- este README de referencia
- imágenes de apoyo funcional en la carpeta `img`

---

## Prueba sugerida

Validar el comportamiento del buscador en `/shop` con un producto que tenga cargados valores en los campos extendidos.

### Producto de prueba

- Nombre del producto: `02-01731`
- `aplicacion`: `Cable SUPERIOR CHEVROLET ONIX / PRISMA 1.4 8v`
- `x_studio_cross`: `SC-G101`

### Búsquedas a realizar

Realizar búsquedas desde el shop con textos como:

- `ONIX`
- `PRISMA`
- `SC-G101`

### Resultado esperado

El buscador del eCommerce debe devolver el producto `02-01731` no solo cuando la coincidencia ocurra sobre los campos estándar, sino también cuando la coincidencia provenga exclusivamente de los campos:

- `aplicacion`
- `x_studio_cross`

De esta manera, el producto debe poder encontrarse aun cuando el texto ingresado no coincida con el nombre del producto ni con la descripción de venta.

---

## Consideraciones

- La implementación está pensada para extender el comportamiento estándar sin reemplazarlo.
- Si en el entorno de prueba el nombre técnico de alguno de los campos difiere, deberá ajustarse en el código.
- No se realizaron cambios visuales sobre el eCommerce.