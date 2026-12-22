# Copyright 2026 Odoo Community Association (OCA)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class ProjectProject(models.Model):
    _inherit = "project.project"

    pole_ids = fields.Many2many(
        comodel_name="project.pole",
        relation="project_project_pole_rel",
        column1="project_id",
        column2="pole_id",
        string="Poles",
        check_company=True,
        domain="[('company_id', '=', company_id)]",
    )

    @api.constrains("pole_ids", "company_id")
    def _check_poles_company(self):
        for project in self:
            if project.pole_ids.filtered(
                lambda pole: pole.company_id != project.company_id
            ):
                raise ValidationError(
                    _("Project poles must belong to the project company.")
                )
