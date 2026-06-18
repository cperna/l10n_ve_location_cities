from odoo import models, fields, api

class ResCompany(models.Model):
    _inherit = "res.company"

    city_id = fields.Many2one('res.country.city', related='partner_id.city_id', readonly=False)
    municipality = fields.Many2one('res.country.municipality', related='partner_id.municipality', readonly=False)
    parish_id = fields.Many2one('res.country.parish', related='partner_id.parish_id', readonly=False)

    @api.onchange('city_id')
    def _onchange_city_id_ve(self):
        if self.city_id:
            if self.city_id.state_id:
                self.state_id = self.city_id.state_id
            if hasattr(self.city_id, "municipality_id") and self.city_id.municipality_id:
                self.municipality = self.city_id.municipality_id
            if hasattr(self.city_id, "parish_id") and self.city_id.parish_id:
                self.parish_id = self.city_id.parish_id
