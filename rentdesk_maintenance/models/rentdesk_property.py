from odoo import api, fields, models


class RentdeskProperty(models.Model):
    _name = "rentdesk.property"
    _description = "Rental Property"
    _order = "name"

    name = fields.Char(required=True)
    street = fields.Char()
    city = fields.Char()
    owner_id = fields.Many2one("res.partner", string="Owner")
    manager_id = fields.Many2one("res.users", string="Manager", default=lambda self: self.env.user)
    unit_ids = fields.One2many("rentdesk.unit", "property_id", string="Units")
    request_ids = fields.One2many("rentdesk.request", "property_id", string="Requests")
    open_request_count = fields.Integer(compute="_compute_open_request_count")
    public_form = fields.Boolean(string="Show on tenant form", default=True)
    active = fields.Boolean(default=True)

    @api.depends("request_ids.state")
    def _compute_open_request_count(self):
        for rec in self:
            rec.open_request_count = len(rec.request_ids.filtered(lambda r: r.state not in ("done", "cancelled")))

    def action_open_requests(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": self.name,
            "res_model": "rentdesk.request",
            "view_mode": "tree,form",
            "domain": [("property_id", "=", self.id)],
            "context": {"default_property_id": self.id},
        }


class RentdeskUnit(models.Model):
    _name = "rentdesk.unit"
    _description = "Rental Unit"
    _order = "property_id, name"

    name = fields.Char(required=True)
    property_id = fields.Many2one("rentdesk.property", required=True, ondelete="cascade")
    tenant_id = fields.Many2one("res.partner", string="Current tenant")
    active = fields.Boolean(default=True)

    @api.depends("name", "property_id.name")
    def _compute_display_name(self):
        for rec in self:
            rec.display_name = "%s / %s" % (rec.property_id.name or "", rec.name or "")
