# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo.tests import TransactionCase


class TestSaleOrderReportWithoutPrice(TransactionCase):
    def test_report_action_loads(self):
        report = self.env.ref(
            "sale_order_report_without_price.action_report_saleorder_without_price"
        )
        self.assertEqual(report.model, "sale.order")
        self.assertTrue(
            self.env.ref(
                "sale_order_report_without_price.report_saleorder_document_without_price"
            )
        )
