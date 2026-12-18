import re

from odoo import api, fields, models

DEFAULT_EMERGENCY = "gas,smell gas,flood,flooding,sparks,smoke,fire,no heat,sewage,burst,carbon monoxide,no power"
def rentdesk_param(env, key, default=""):
    icp = env["ir.config_parameter"].sudo()
    getter = getattr(icp, "get_param", None) or icp.get_str
    return getter(key) or default


DEFAULT_HIGH = "leak,leaking,no hot water,broken lock,lock,locked out,no water,toilet,ac not,not cooling,mold,window broken"


class RentdeskRequest(models.Model):
    _name = "rentdesk.request"
    _description = "Maintenance Request"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "priority_rank, create_date desc"

    name = fields.Char(string="Reference", default="New", readonly=True, copy=False)
    property_id = fields.Many2one("rentdesk.property", tracking=True)
    unit_id = fields.Many2one("rentdesk.unit", domain="[('property_id', '=', property_id)]", tracking=True)
    unit_label = fields.Char(string="Unit (as typed)")
    tenant_name = fields.Char()
    tenant_email = fields.Char()
    tenant_phone = fields.Char()
    category = fields.Selection(
        [
            ("plumbing", "Plumbing"),
            ("electrical", "Electrical"),
            ("hvac", "Heating / Cooling"),
            ("appliance", "Appliance"),
            ("door_lock", "Door / Lock / Window"),
            ("pest", "Pest"),
            ("other", "Other"),
        ],
        default="other",
        required=True,
    )
    description = fields.Text(required=True)
    urgency = fields.Selection(
        [("emergency", "Emergency"), ("high", "High"), ("normal", "Normal")],
        compute="_compute_urgency",
        store=True,
        readonly=False,
        tracking=True,
    )
    urgency_match = fields.Char(compute="_compute_urgency", store=True, readonly=False, string="Matched word")
    priority_rank = fields.Integer(compute="_compute_priority_rank", store=True)
    state = fields.Selection(
        [
            ("new", "New"),
            ("scheduled", "Scheduled"),
            ("in_progress", "In progress"),
            ("waiting", "Waiting parts"),
            ("done", "Done"),
            ("cancelled", "Cancelled"),
        ],
        default="new",
        required=True,
        tracking=True,
    )
    vendor_id = fields.Many2one("res.partner", string="Vendor", tracking=True)
    scheduled_date = fields.Datetime(tracking=True)
    completed_date = fields.Datetime(readonly=True)
    permission_to_enter = fields.Boolean()
    pets = fields.Boolean(string="Pets in unit")
    labor_cost = fields.Float()
    material_cost = fields.Float()
    total_cost = fields.Float(compute="_compute_total_cost", store=True)
    bill_to_owner = fields.Boolean()
    source = fields.Selection([("web", "Tenant form"), ("staff", "Staff")], default="staff", readonly=True)
    color = fields.Integer()

    @api.model
    def _word_list(self, key, default):
        raw = rentdesk_param(self.env, key, default)
        return [w.strip().lower() for w in raw.split(",") if w.strip()]

    @api.depends("description", "category")
    def _compute_urgency(self):
        emergency = self._word_list("rentdesk.emergency_words", DEFAULT_EMERGENCY)
        high = self._word_list("rentdesk.high_words", DEFAULT_HIGH)
        for rec in self:
            text = " %s " % re.sub(r"\s+", " ", (rec.description or "").lower())
            level, hit = "normal", False
            for word in emergency:
                if " %s" % word in text:
                    level, hit = "emergency", word
                    break
            if not hit:
                for word in high:
                    if " %s" % word in text:
                        level, hit = "high", word
                        break
            rec.urgency = level
            rec.urgency_match = hit or False

    @api.depends("urgency")
    def _compute_priority_rank(self):
        ranks = {"emergency": 0, "high": 1, "normal": 2}
        for rec in self:
            rec.priority_rank = ranks.get(rec.urgency or "normal", 2)

    @api.depends("labor_cost", "material_cost")
    def _compute_total_cost(self):
        for rec in self:
            rec.total_cost = (rec.labor_cost or 0.0) + (rec.material_cost or 0.0)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("name", "New") == "New":
                vals["name"] = self.env["ir.sequence"].next_by_code("rentdesk.request") or "New"
        return super().create(vals_list)

    def write(self, vals):
        if vals.get("state") == "done" and "completed_date" not in vals:
            vals["completed_date"] = fields.Datetime.now()
        return super().write(vals)

    def action_schedule(self):
        self.write({"state": "scheduled"})

    def action_start(self):
        self.write({"state": "in_progress"})

    def action_done(self):
        self.write({"state": "done"})

    def _rentdesk_notify(self):
        mail = self.env["mail.mail"].sudo()
        manager_email = rentdesk_param(self.env, "rentdesk.notify_email") or self.env.company.email
        for rec in self:
            tag = (rec.urgency or "normal").upper()
            place = rec.unit_id.display_name or ("%s %s" % (rec.property_id.name or "", rec.unit_label or "")).strip()
            body = "<p>%s</p><p>%s</p><p>%s %s %s</p>" % (
                place,
                (rec.description or "").replace("<", "&lt;"),
                rec.tenant_name or "",
                rec.tenant_email or "",
                rec.tenant_phone or "",
            )
            if manager_email:
                mail.create({
                    "subject": "[%s] %s %s" % (tag, rec.name, place),
                    "email_to": manager_email,
                    "body_html": body,
                    "auto_delete": True,
                })
            if rec.tenant_email:
                note = rentdesk_param(self.env, "rentdesk.emergency_note")
                mail.create({
                    "subject": "Maintenance request %s received" % rec.name,
                    "email_to": rec.tenant_email,
                    "body_html": "<p>We received your request %s.</p><p>%s</p>" % (rec.name, note),
                    "auto_delete": True,
                })
