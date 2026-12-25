# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo.tests import TransactionCase


class TestSaleOrderLineMenu(TransactionCase):
    def test_date_order_related_to_order(self):
        partner = self.env["res.partner"].create({"name": "Menu Customer"})
        order = self.env["sale.order"].create({"partner_id": partner.id})
        product = self.env["product.product"].create({"name": "Menu Product"})
        line = self.env["sale.order.line"].create(
            {"order_id": order.id, "product_id": product.id}
        )
        self.assertEqual(line.date_order, order.date_order)
