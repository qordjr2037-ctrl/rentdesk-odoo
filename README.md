# RentDesk Maintenance Requests for Odoo

Free Odoo module for landlords, property managers and equipment rental shops: a public tenant maintenance request form, automatic urgency flags, and a work order queue with vendors, schedule, costs and chatter.

Module folder: `rentdesk_maintenance`. Branches: `20.0`, `19.0`, `18.0`, `17.0` (this branch: `19.0`). License LGPL-3.

## What it does

- Public request form (no portal login) for tenants: unit, problem, photos, contact.
- Urgency flags from the description (leak, no heat, gas smell, lockout and similar words go to the top).
- Work order queue: assign a vendor, schedule a visit, log cost, keep the thread in chatter.
- Works with the standard Odoo Maintenance and Contacts apps.

## Install

1. Copy `rentdesk_maintenance` into your addons path (or install it from the Odoo Apps store: https://apps.odoo.com/apps/modules/19.0/rentdesk_maintenance).
2. Update the apps list, search for "RentDesk", install.
3. Share the form link from *Maintenance > RentDesk > Request form*.

## Related Odoo apps (same author)

| App | What it adds | Odoo Apps |
|---|---|---|
| RentDesk Pro | SLA timers, vendor portal links, recurring inspections | https://apps.odoo.com/apps/modules/19.0/rentdesk_maintenance_pro |
| Equipment QR Requests | Scan a QR sticker on a machine, report a fault without login, print QR label sheets | https://apps.odoo.com/apps/modules/19.0/rentdesk_equipment_qr |
| Maintenance Checklists | Inspection checklists per equipment or category, pass/fail ranges, PDF inspection report | https://apps.odoo.com/apps/modules/19.0/rentdesk_maintenance_checklist |
| MSPDocs | Client asset register, warranty / domain / SSL expiry checks, runbook review reminders | https://apps.odoo.com/apps/modules/19.0/mspdocs_it_documentation |

Free browser tool: [equipment QR label sheet generator](https://qordjr2037-ctrl.github.io/industry-ops-desk/asset-qr-labels/?src=gh-rentdesk-odoo) (prints asset QR stickers, nothing is uploaded).

More tools for one trade at a time: https://qordjr2037-ctrl.github.io/industry-ops-desk/?src=gh-rentdesk-odoo
