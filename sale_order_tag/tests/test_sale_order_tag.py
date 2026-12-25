# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo import Command
from odoo.tests import TransactionCase


class TestSaleOrderTag(TransactionCase):
    def test_tag_on_order(self):
        tag = self.env["sale.order.tag"].create({"name": "VIP"})
        partner = self.env["res.partner"].create({"name": "Tag Customer"})
        order = self.env["sale.order"].create(
            {"partner_id": partner.id, "so_tag_ids": [Command.link(tag.id)]}
        )
        self.assertIn(tag, order.so_tag_ids)
