# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo.tests import TransactionCase


class TestSaleOrderLineNote(TransactionCase):
    def test_note_field_roundtrip(self):
        partner = self.env["res.partner"].create({"name": "Note Customer"})
        order = self.env["sale.order"].create({"partner_id": partner.id})
        product = self.env["product.product"].create({"name": "Note Product"})
        line = self.env["sale.order.line"].create(
            {"order_id": order.id, "product_id": product.id, "note": "Handle with care"}
        )
        self.assertEqual(line.note, "Handle with care")
