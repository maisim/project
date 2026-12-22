# Copyright 2026 Odoo Community Association (OCA)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.exceptions import AccessError, ValidationError
from odoo.tests.common import TransactionCase, new_test_user, tagged


@tagged("post_install", "-at_install")
class TestProjectPole(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.other_company = cls.env["res.company"].create({"name": "Company B"})
        cls.Pole = cls.env["project.pole"]
        cls.manager = new_test_user(
            cls.env,
            login="project_pole_manager",
            groups=(
                "base.group_user,project.group_project_user,"
                "project_pole.group_project_pole_manager"
            ),
            company_id=cls.company.id,
            company_ids=[(6, 0, [cls.company.id])],
        )
        cls.user = new_test_user(
            cls.env,
            login="project_pole_user",
            groups="base.group_user,project.group_project_user",
            company_id=cls.company.id,
            company_ids=[(6, 0, [cls.company.id])],
        )
        cls.pole_a = cls.Pole.with_user(cls.manager).create(
            {"name": "Pole A", "company_id": cls.company.id}
        )
        cls.pole_b = cls.Pole.create(
            {"name": "Pole B", "company_id": cls.other_company.id}
        )

    def test_manager_can_create_and_user_cannot(self):
        pole = self.Pole.with_user(self.manager).create(
            {"name": "Pole Manager", "company_id": self.company.id}
        )
        self.assertEqual(pole.company_id, self.company)
        with self.assertRaises(AccessError):
            self.Pole.with_user(self.user).create(
                {"name": "Pole User", "company_id": self.company.id}
            )

    def test_pole_company_rule(self):
        visible = self.Pole.with_user(self.user).search([])
        self.assertIn(self.pole_a, visible)
        self.assertNotIn(self.pole_b, visible)
        with self.assertRaises(AccessError):
            self.pole_b.with_user(self.user).read(["name"])

    def test_project_and_task_poles(self):
        project = self.env["project.project"].create(
            {"name": "Project A", "company_id": self.company.id}
        )
        project.pole_ids = [(6, 0, [self.pole_a.id])]
        self.assertEqual(project.pole_ids, self.pole_a)
        with self.assertRaises(ValidationError):
            project.pole_ids = [(6, 0, [self.pole_b.id])]
        task = self.env["project.task"].create(
            {"name": "Task A", "project_id": project.id}
        )
        task.pole_ids = [(6, 0, [self.pole_a.id])]
        self.assertEqual(task.pole_ids, self.pole_a)
        with self.assertRaises(ValidationError):
            task.pole_ids = [(6, 0, [self.pole_b.id])]
