# Copyright 2026 Odoo Community Association (OCA)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

{
    "name": "Project Type Multicompany",
    "summary": "Make project types specific to a company",
    "version": "16.0.1.0.0",
    "category": "Project",
    "website": "https://github.com/OCA/project",
    "author": "Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "application": False,
    "installable": True,
    "depends": [
        "project_type",
    ],
    "data": [
        "security/project_type_multicompany_security.xml",
        "security/ir.model.access.csv",
        "views/project_type_views.xml",
    ],
}
