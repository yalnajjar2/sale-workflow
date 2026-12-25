#!/usr/bin/env bash
# Clone the OCA dependency repositories (branch 19.0) next to sale-workflow,
# exactly as set up in the Codespace on 2026-12-25.
set -euo pipefail

DEST="$(cd "$(dirname "$0")/.." && pwd)/oca-addons"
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
