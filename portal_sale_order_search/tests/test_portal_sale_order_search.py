# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from unittest.mock import Mock, patch

from odoo.tests import TransactionCase

from odoo.addons.portal_sale_order_search.controllers.main import (
    CustomerPortalSaleOrderSearch,
)


class TestPortalSaleOrderSearch(TransactionCase):
    def _domain(self, search, search_in):
        controller = CustomerPortalSaleOrderSearch()
        fake_request = Mock()
        fake_request.params = {"search": search, "search_in": search_in}
        with patch(
            "odoo.addons.portal_sale_order_search.controllers.main.request",
            fake_request,
        ):
            return controller._get_search_order_domain(search)

    def test_search_by_name_domain(self):
        domain = self._domain("S0001", "name")
        self.assertIn(("name", "ilike", "S0001"), list(domain))

    def test_search_all_covers_ref_and_partner(self):
        domain = str(self._domain("abc", "all"))
        self.assertIn("client_order_ref", domain)
        self.assertIn("partner_id.name", domain)
