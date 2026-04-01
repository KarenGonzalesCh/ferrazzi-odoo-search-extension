# Extensión del Motor de Búsqueda eCommerce - Campo Custom Studio

### Contexto del Requerimiento
Se ha implementado un campo personalizado mediante Odoo Studio llamado `x_studio_buscador_web` en el modelo `product.template`. Este campo consolida información técnica de Aplicaciones y Cross References para facilitar la localización de repuestos.

![Campos de Interés](./img/campos_interes.png)
*Imagen 1: Detalle del campo personalizado x_studio_buscador_web en la ficha del producto.*

### Problema
El motor de sugerencias rápidas (Typeahead) de Odoo eCommerce no indexa campos `x_studio_*` de forma nativa. Se requiere que el contenido de este campo sea buscable para que los clientes encuentren productos por aplicaciones específicas, sin alterar los campos `default_code` o `barcode`, los cuales son de uso exclusivo administrativo/logístico.

![Barra de Búsqueda](./img/search_bar.jpg)
*Imagen 2: Ejemplo del componente visual donde se requiere la indexación del campo.*

### Solución Técnica Propuesta
Se solicita la integración de los siguientes fragmentos de código (disponibles en este repositorio) en la rama principal:

1. **Lógica de Servidor (Python):** Extensión del método `_search_get_details` en el modelo `product.template` para incluir `x_studio_buscador_web` en los campos de búsqueda (`search_fields`).

2. **Interfaz de Usuario (XML):**
   Herencia de la plantilla `website.s_searchbar` para habilitar el atributo `data-fields` incluyendo el campo personalizado.

### Estructura del Repositorio
- `/models/product_template.py`: Extensión del modelo.
- `/views/website_sale_templates.xml`: Herencia de vista para el snippet de búsqueda.
- `__manifest__.py`: Declaración del módulo.
- `/img/`: Capturas de pantalla de referencia.