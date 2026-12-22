# Copyright 2026 Odoo Community Association (OCA)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class ProjectTask(models.Model):
    _inherit = "project.task"

    pole_ids = fields.Many2many(
        comodel_name="project.pole",
        relation="project_task_pole_rel",
        column1="task_id",
        column2="pole_id",
        string="Poles",
        check_company=True,
        domain="[('company_id', '=', company_id)]",
    )

    @api.constrains("pole_ids", "company_id")
    def _check_poles_company(self):
        for task in self:
            if task.pole_ids.filtered(lambda pole: pole.company_id != task.company_id):
                raise ValidationError(_("Task poles must belong to the task company."))
