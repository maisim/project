# Copyright 2026 Odoo Community Association (OCA)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import fields, models


class ProjectPole(models.Model):
    _name = "project.pole"
    _description = "Project Pole"
    _order = "sequence, name"

    name = fields.Char(required=True, translate=True)
    code = fields.Char(copy=False)
    company_id = fields.Many2one(
        comodel_name="res.company",
        string="Company",
        required=True,
        default=lambda self: self.env.company
        or self.env["res.company"].search([], limit=1),
        index=True,
        ondelete="cascade",
    )
    active = fields.Boolean(default=True)
    sequence = fields.Integer(default=10)
