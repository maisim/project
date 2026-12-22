# Copyright 2026 Odoo Community Association (OCA)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

{
    "name": "Project Pole",
    "summary": "Manage company-specific project poles on projects and tasks",
    "version": "16.0.1.0.0",
    "category": "Project",
    "website": "https://github.com/OCA/project",
    "author": "Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "application": False,
    "installable": True,
    "depends": [
        "project",
    ],
    "data": [
        "security/project_pole_security.xml",
        "security/ir.model.access.csv",
        "views/project_pole_views.xml",
        "views/project_project_views.xml",
        "views/project_task_views.xml",
    ],
}
