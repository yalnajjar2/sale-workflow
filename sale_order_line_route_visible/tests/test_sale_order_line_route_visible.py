# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo.tests import TransactionCase


class TestSaleOrderLineRouteVisible(TransactionCase):
    def test_route_view_loads(self):
        view = self.env.ref("sale_order_line_route_visible.view_order_form_route_visible")
        self.assertEqual(view.model, "sale.order")
        self.assertIn("route_ids", self.env["sale.order.line"]._fields)
