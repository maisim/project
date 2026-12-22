# Copyright 2026 Odoo Community Association (OCA)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class ProjectType(models.Model):
    _inherit = "project.type"

    company_id = fields.Many2one(
        comodel_name="res.company",
        string="Company",
        required=True,
        default=lambda self: self.env.company
        or self.env["res.company"].search([], limit=1),
        index=True,
        ondelete="cascade",
    )

    @api.constrains("company_id", "parent_id")
    def _check_parent_company(self):
        for project_type in self:
            if (
                project_type.parent_id
                and project_type.parent_id.company_id != project_type.company_id
            ):
                raise ValidationError(
                    _(
                        "A project subtype must belong to the same company as "
                        "its parent type."
                    )
                )
