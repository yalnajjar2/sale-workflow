# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo.tests import TransactionCase


class TestPartnerSalePivot(TransactionCase):
    def test_views_and_action_load(self):
        self.assertTrue(self.env.ref("partner_sale_pivot.view_partner_form"))
        self.assertTrue(self.env.ref("partner_sale_pivot.sale_report_view_form"))
        action = self.env.ref("partner_sale_pivot.sale_report_action")
        self.assertEqual(action.res_model, "sale.report")

    def test_sale_report_searchable_by_partner(self):
        partner = self.env["res.partner"].create({"name": "Pivot Customer"})
        self.env["sale.report"].search([("partner_id", "=", partner.id)], limit=1)
