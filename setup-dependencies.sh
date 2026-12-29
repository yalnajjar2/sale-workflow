#!/usr/bin/env bash
# Clone the dependency repositories (branch 19.0) next to sale-workflow,
# exactly as set up in the Codespace on 2026-12-25.
set -euo pipefail

DEST="$(cd "$(dirname "$0")/.." && pwd)/dependency-addons"
mkdir -p "$DEST"

REPOS=(
  account-financial-tools
  account-payment
  server-ux
  server-tools
  product-attribute
  queue
  stock-logistics-workflow
  stock-logistics-warehouse
  web
  partner-contact
  calendar
  hr
  contract
  account-invoicing
  website
  brand
  bank-payment
  account-closing
  account-invoice-reporting
  server-backend
)

for repo in "${REPOS[@]}"; do
  if [ -d "$DEST/$repo/.git" ]; then
    echo "exists: $repo"
  else
    git clone --depth 1 -b 19.0 "https://github.com/OCA/$repo.git" "$DEST/$repo"
  fi
done

echo
echo "Done. Next:"
echo "  docker compose up -d"
echo "  # queue_job needs openupgradelib inside the container:"
echo "  docker compose exec odoo pip install openupgradelib"
echo "  docker compose restart odoo"

# Compatibility fix: account_invoice_fixed_discount and
# account_invoice_triple_discount exclude each other, which blocks
# installing sale_fixed_discount together with sale_triple_discount.
# Fixed discount takes priority over triple discount when both are set,
# so remove both excludes entries from the cloned dependency manifests.
for manifest in \
  "$DEST/account-invoicing/account_invoice_fixed_discount/__manifest__.py" \
  "$DEST/account-invoicing/account_invoice_triple_discount/__manifest__.py"; do
  if [ -f "$manifest" ]; then
    sed -i '/"excludes":/d' "$manifest"
    echo "patched excludes: $manifest"
  fi
done

# Arabic translations for dependency modules that ship without ar.po
# (secondary unit of measure fields shown in sale/stock screens).
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
for pair in \
  "product-attribute/product_secondary_unit" \
  "stock-logistics-warehouse/stock_secondary_unit"; do
  module="${pair##*/}"
  src="$SCRIPT_DIR/i18n_dependencies/$module/ar.po"
  dst="$DEST/$pair/i18n/ar.po"
  if [ -f "$src" ] && [ -d "$(dirname "$dst")" ]; then
    cp "$src" "$dst"
    echo "installed Arabic translation: $dst"
  fi
done
