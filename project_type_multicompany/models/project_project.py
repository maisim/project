# Copyright 2026 Odoo Community Association (OCA)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class ProjectProject(models.Model):
    _inherit = "project.project"

    type_id = fields.Many2one(
        comodel_name="project.type",
        string="Type",
        copy=True,
        check_company=True,
        domain="[('project_ok', '=', True), ('company_id', '=', company_id)]",
    )

    @api.constrains("type_id", "company_id")
    def _check_type_company(self):
        for project in self:
            if (
                project.type_id
                and project.company_id
                and project.type_id.company_id != project.company_id
            ):
                raise ValidationError(
                    _("The project type must belong to the project company.")
                )
