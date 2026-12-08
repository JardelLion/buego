from odoo import models, fields, api, _

class ResPartnerInherit(models.Model):
    _inherit = 'res.partner'

    destination_ids = fields.One2many('buego.destination', 'partner_id', string='Destinations')
    destination_count = fields.Integer("Destination Count", compute='_compute_destination_count')
    birth_date = fields.Date("Birth Date")
    age = fields.Integer(string="Age", compute="_compute_age", store=True)

    @api.depends("birth_date")
    def _compute_age(self):
        today = fields.Date.context_today(self)
        for partner in self:
            if partner.birth_date:
                years = today.year - partner.birth_date.year
                if (today.month, today.day) < (partner.birth_date.month, partner.birth_date.day):
                    years -= 1
                partner.age = max(years, 0)
            else:
                partner.age = 0


    @api.depends('destination_ids')
    def _compute_destination_count(self):
        for rec in self:
            rec.destination_count = len(rec.destination_ids.ids)


    def action_destination(self):
        self.ensure_one()
        return {
            'name': _('Destination'),
            'type': 'ir.actions.act_window',
            'res_model': 'buego.destination',
            'view_mode': 'kanban,form',
            'domain': [('id', 'in', self.destination_ids.ids)]
        }