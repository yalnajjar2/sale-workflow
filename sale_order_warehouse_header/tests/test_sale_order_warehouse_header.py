# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo.tests import TransactionCase


class TestSaleOrderWarehouseHeader(TransactionCase):
    def test_warehouse_header_views_load(self):
        for xmlid in (
            "view_order_form_inherit_warehouse_header",
            "sale_order_view_form_inherit_warehouse_header",
            "view_sales_order_filter_inherit_warehouse_header",
        ):
            view = self.env.ref(f"sale_order_warehouse_header.{xmlid}")
            self.assertEqual(view.model, "sale.order")
        self.assertIn("warehouse_id", self.env["sale.order"]._fields)
