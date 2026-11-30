from odoo import fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    internal_code = fields.Char(
        string="Internal code",
        index=True,
        copy=False,
        help="Internal reference used by the company to identify this contact.",
    )
