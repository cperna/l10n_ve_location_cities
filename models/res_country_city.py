from odoo import fields, models, api


class ResCountryCity(models.Model):
    _inherit = "res.country.city"

    municipality_id = fields.Many2one(
        "res.country.municipality",
        string="Municipio",
        domain="[('state_id', '=', state_id)]"
    )
    parish_id = fields.Many2one(
        "res.country.parish",
        string="Parroquia",
        domain="[('municipality_id', '=', municipality_id)]"
    )
    zipcode = fields.Char(
        string="Código Postal"
    )

    @api.onchange("state_id")
    def _onchange_state_id(self):
        if self.state_id:
            self.country_id = self.state_id.country_id
            if self.municipality_id and self.state_id not in self.municipality_id.state_id:
                self.municipality_id = False
                self.parish_id = False

    @api.onchange("municipality_id")
    def _onchange_municipality_id(self):
        if self.municipality_id:
            if not self.state_id and self.municipality_id.state_id:
                self.state_id = self.municipality_id.state_id[:1]
            if self.parish_id and self.parish_id.municipality_id != self.municipality_id:
                self.parish_id = False

    @api.onchange("parish_id")
    def _onchange_parish_id(self):
        if self.parish_id:
            if self.parish_id.municipality_id:
                self.municipality_id = self.parish_id.municipality_id
                if not self.state_id and self.municipality_id.state_id:
                    self.state_id = self.municipality_id.state_id[:1]
