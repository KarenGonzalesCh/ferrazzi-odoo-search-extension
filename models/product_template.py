# -*- coding: utf-8 -*-

from odoo import api, models


class ProductTemplate(models.Model):
    _inherit = "product.template"

    @api.model
    def _search_get_detail(self, website, order, options):
        """
        Extiende la búsqueda del eCommerce para incluir:
        - aplicacion
        - x_studio_cross

        """
        result = super()._search_get_detail(website, order, options)

        search_fields = result.setdefault("search_fields", [])
        fetch_fields = result.setdefault("fetch_fields", [])
        mapping = result.setdefault("mapping", {})

        custom_fields = [
            "aplicacion",
            "x_studio_cross",
        ]

        for field_name in custom_fields:
            if field_name in self._fields:
                if field_name not in search_fields:
                    search_fields.append(field_name)

                if field_name not in fetch_fields:
                    fetch_fields.append(field_name)

                if field_name not in mapping:
                    mapping[field_name] = {
                        "name": field_name,
                        "type": "text",
                        "match": True,
                    }

        return result