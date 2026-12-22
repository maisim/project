# Copyright 2026 Odoo Community Association (OCA)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class ProjectTask(models.Model):
    _inherit = "project.task"

    type_id = fields.Many2one(
        comodel_name="project.type",
        string="Type",
        copy=True,
        check_company=True,
        domain="[('task_ok', '=', True), ('company_id', '=', company_id)]",
    )

    @api.constrains("type_id", "company_id")
    def _check_type_company(self):
        for task in self:
            if (
                task.type_id
                and task.company_id
                and task.type_id.company_id != task.company_id
            ):
                raise ValidationError(
                    _("The task type must belong to the task company.")
                )
