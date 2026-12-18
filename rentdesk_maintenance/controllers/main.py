from odoo import http
from odoo.http import request

from ..models.rentdesk_request import rentdesk_param

CATEGORIES = [
    ("plumbing", "Plumbing"),
    ("electrical", "Electrical"),
    ("hvac", "Heating / Cooling"),
    ("appliance", "Appliance"),
    ("door_lock", "Door / Lock / Window"),
    ("pest", "Pest"),
    ("other", "Other"),
]


class RentdeskForm(http.Controller):

    def _properties(self):
        return request.env["rentdesk.property"].sudo().search([("public_form", "=", True)])

    @http.route("/rentdesk/request", type="http", auth="public", methods=["GET"], sitemap=False)
    def request_form(self, **kw):
        note = rentdesk_param(request.env, "rentdesk.emergency_note")
        return request.render("rentdesk_maintenance.request_form", {
            "properties": self._properties(),
            "categories": CATEGORIES,
            "emergency_note": note,
        })

    @http.route("/rentdesk/request", type="http", auth="public", methods=["POST"], csrf=True, sitemap=False)
    def request_submit(self, **post):
        if post.get("website_url"):
            return request.redirect("/rentdesk/request")
        description = (post.get("description") or "").strip()
        if not description:
            return request.redirect("/rentdesk/request")
        props = self._properties()
        prop = props.filtered(lambda p: str(p.id) == (post.get("property_id") or ""))[:1]
        category = post.get("category") if post.get("category") in dict(CATEGORIES) else "other"
        rec = request.env["rentdesk.request"].sudo().create({
            "property_id": prop.id or False,
            "unit_label": (post.get("unit") or "")[:64],
            "tenant_name": (post.get("name") or "")[:128],
            "tenant_email": (post.get("email") or "")[:128],
            "tenant_phone": (post.get("phone") or "")[:64],
            "category": category,
            "description": description[:4000],
            "permission_to_enter": bool(post.get("permission_to_enter")),
            "pets": bool(post.get("pets")),
            "source": "web",
        })
        rec._rentdesk_notify()
        return request.render("rentdesk_maintenance.request_thanks", {"rec": rec})
