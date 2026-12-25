# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo.tests import TransactionCase


class TestSaleInvoiceFrequency(TransactionCase):
    def test_frequency_propagates_from_partner_to_order(self):
        frequency = self.env["sale.invoice.frequency"].create({"name": "Monthly"})
        partner = self.env["res.partner"].create(
            {"name": "Frequency Customer", "invoice_frequency_id": frequency.id}
        )
        order = self.env["sale.order"].create({"partner_id": partner.id})
        self.assertEqual(order.invoice_frequency_id, frequency)
