from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestRentdeskRequest(TransactionCase):

    def test_urgency_and_sequence(self):
        prop = self.env["rentdesk.property"].create({"name": "Maple Court"})
        unit = self.env["rentdesk.unit"].create({"name": "2B", "property_id": prop.id})
        Req = self.env["rentdesk.request"]
        gas = Req.create({"description": "I smell gas in the kitchen", "unit_id": unit.id, "property_id": prop.id})
        leak = Req.create({"description": "Sink is leaking under the cabinet"})
        bulb = Req.create({"description": "Hallway bulb is out"})
        self.assertEqual(gas.urgency, "emergency")
        self.assertEqual(leak.urgency, "high")
        self.assertEqual(bulb.urgency, "normal")
        self.assertTrue(gas.name.startswith("MR-"))
        self.assertEqual(unit.display_name, "Maple Court / 2B")
        self.assertEqual(prop.open_request_count, 1)
        gas.action_done()
        self.assertTrue(gas.completed_date)
        first = Req.search([("id", "in", (gas | leak | bulb).ids)], limit=1)
        self.assertEqual(first, gas)

    def test_public_form(self):
        self.env["rentdesk.property"].create({"name": "Oak House"})
        rec = self.env["rentdesk.request"].create({"description": "No heat since last night", "source": "web", "tenant_email": "t@example.com"})
        rec._rentdesk_notify()
        self.assertEqual(rec.urgency, "emergency")
