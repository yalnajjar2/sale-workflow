# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo.tests import TransactionCase


class TestSaleElaborationBrand(TransactionCase):
    def test_brand_field_on_stock_move(self):
        self.assertIn("product_brand_id", self.env["stock.move"]._fields)
        brand = self.env["product.brand"].create({"name": "Test Brand"})
        product = self.env["product.product"].create(
            {"name": "Branded Product", "product_brand_id": brand.id}
        )
        move = self.env["stock.move"].new({"product_id": product.id})
        self.assertEqual(move.product_brand_id, brand)
