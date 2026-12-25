# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo.tests import TransactionCase


class TestSaleOrderManualLock(TransactionCase):
    def test_manual_lock_view_loads(self):
        view = self.env.ref("sale_order_manual_lock.view_order_form_manual_lock")
        self.assertEqual(view.model, "sale.order")
        self.assertIn("locked", self.env["sale.order"]._fields)
