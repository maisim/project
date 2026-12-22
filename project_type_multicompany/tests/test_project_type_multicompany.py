# Copyright 2026 Odoo Community Association (OCA)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.exceptions import AccessError, ValidationError
from odoo.tests.common import TransactionCase, new_test_user, tagged


@tagged("post_install", "-at_install")
class TestProjectTypeMulticompany(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.other_company = cls.env["res.company"].create({"name": "Company B"})
        cls.ProjectType = cls.env["project.type"]
        cls.manager = new_test_user(
            cls.env,
            login="project_type_manager",
            groups=(
                "base.group_user,project.group_project_user,"
                "project_type_multicompany.group_project_type_manager"
            ),
            company_id=cls.company.id,
            company_ids=[(6, 0, [cls.company.id])],
        )
        cls.user = new_test_user(
            cls.env,
            login="project_type_user",
            groups="base.group_user,project.group_project_user",
            company_id=cls.company.id,
            company_ids=[(6, 0, [cls.company.id])],
        )
        cls.type_a = cls.ProjectType.with_user(cls.manager).create(
            {"name": "Type A", "company_id": cls.company.id}
        )
        cls.type_b = cls.ProjectType.create(
            {"name": "Type B", "company_id": cls.other_company.id}
        )

    def test_type_manager_can_create_and_user_cannot(self):
        new_type = self.ProjectType.with_user(self.manager).create(
            {"name": "Type Manager", "company_id": self.company.id}
        )
        self.assertEqual(new_type.company_id, self.company)
        with self.assertRaises(AccessError):
            self.ProjectType.with_user(self.user).create(
                {"name": "Type User", "company_id": self.company.id}
            )

    def test_type_company_rule(self):
        visible = self.ProjectType.with_user(self.user).search([])
        self.assertIn(self.type_a, visible)
        self.assertNotIn(self.type_b, visible)
        with self.assertRaises(AccessError):
            self.type_b.with_user(self.user).read(["name"])

    def test_parent_must_belong_to_same_company(self):
        with self.assertRaises(ValidationError):
            self.ProjectType.create(
                {
                    "name": "Subtype",
                    "company_id": self.company.id,
                    "parent_id": self.type_b.id,
                }
            )
        child = self.ProjectType.create(
            {
                "name": "Subtype",
                "company_id": self.company.id,
                "parent_id": self.type_a.id,
            }
        )
        self.assertEqual(child.parent_id, self.type_a)

    def test_project_and_task_reject_other_company_type(self):
        project = self.env["project.project"].create(
            {"name": "Project A", "company_id": self.company.id}
        )
        with self.assertRaises(ValidationError):
            project.type_id = self.type_b
        project.type_id = self.type_a
        self.assertEqual(project.type_id, self.type_a)
        task = self.env["project.task"].create(
            {"name": "Task A", "project_id": project.id}
        )
        with self.assertRaises(ValidationError):
            task.type_id = self.type_b
