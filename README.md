# RentDesk Maintenance Requests for Odoo

Free Odoo module for landlords and property managers: a public tenant maintenance request form, automatic urgency flags, and a work order queue with vendors, schedule, costs and chatter.

Module folder: `rentdesk_maintenance`. Branches: `20.0`, `19.0`, `18.0`, `17.0` (this branch: `19.0`). License LGPL-3.

## What it does

- Public request form at `/rentdesk/request` (no login) for tenants: property, unit, category, description, contact, permission to enter, pets.
- Urgency triage from the description: emergency words (gas, flood, fire, no heat, sewage...) and high words (leak, locked out, no hot water, mold...) sort the queue; both word lists are editable in system parameters.
- Work order queue: vendor, scheduled date, status (new, scheduled, in progress, waiting parts, done), labor and material cost, bill-to-owner flag, chatter.
- Only depends on `mail`.

## Install

1. Copy `rentdesk_maintenance` into your addons path (or install it from the Odoo Apps store: https://apps.odoo.com/apps/modules/19.0/rentdesk_maintenance).
2. Update the apps list, search for "RentDesk", install.
3. Mark a property as public form, then share `https://<your-odoo>/rentdesk/request` with tenants. Requests appear under *Maintenance Desk > Requests*.

## Related Odoo apps (same author)

| App | What it adds | Odoo Apps |
|---|---|---|
| RentDesk Pro | SLA deadlines and vendor links on top of this module | https://apps.odoo.com/apps/modules/19.0/rentdesk_maintenance_pro |
| Equipment QR Requests | QR sticker per equipment: scan, report a fault without login (duplicate warning), print QR label PDF | https://apps.odoo.com/apps/modules/19.0/rentdesk_equipment_qr |
| Maintenance Checklists | Checklist templates per equipment or category, required items, numeric pass/fail ranges, corrective request on fail, PDF report | https://apps.odoo.com/apps/modules/19.0/rentdesk_maintenance_checklist |
| MSPDocs | Client asset register, warranty / domain / SSL expiry checks, runbook review reminders | https://apps.odoo.com/apps/modules/19.0/mspdocs_it_documentation |

Free browser tool: [equipment QR label sheet generator](https://qordjr2037-ctrl.github.io/industry-ops-desk/asset-qr-labels/?src=gh-rentdesk-odoo) (prints asset QR stickers, nothing is uploaded).

More tools for one trade at a time: https://qordjr2037-ctrl.github.io/industry-ops-desk/?src=gh-rentdesk-odoo
