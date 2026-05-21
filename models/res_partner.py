from odoo import fields, models, api


class ResPartner(models.Model):
    _inherit = "res.partner"

    @api.onchange("city_id")
    def _onchange_city_id_ve(self):
        if self.city_id:
            if self.city_id.state_id:
                self.state_id = self.city_id.state_id
            if hasattr(self.city_id, "municipality_id") and self.city_id.municipality_id:
                self.municipality = self.city_id.municipality_id
            if hasattr(self.city_id, "parish_id") and self.city_id.parish_id:
                self.parish_id = self.city_id.parish_id
