# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo.tests import TransactionCase


class TestSaleStockDeliveryState(TransactionCase):
    def test_delivery_status_field(self):
        self.assertIn("delivery_status", self.env["sale.order"]._fields)
        partner = self.env["res.partner"].create({"name": "Delivery Customer"})
        order = self.env["sale.order"].create({"partner_id": partner.id})
        # Reading the computed field must not raise on a fresh order.
        self.assertIn(order.delivery_status, (False, "pending", "started", "partial", "full"))
