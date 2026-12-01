from odoo import models, api, fields

class BuegoRating(models.Model):
    _name = 'buego.rating'
    _description = 'Buego Rating'

    name = fields.Char("Name")
    trip_id = fields.Many2one("buego.trip", 'Trip', required=True)
    reviewer_id = fields.Many2one("res.partner", "Reviewer", help='Who make the Review')
    reviewed_partner_id = fields.Many2one('res.partner', 'Partner', help='who was reviewed')
    rating = fields.Float("Rating")
    comment = fields.Text("Comment")
    rating_date = fields.Datetime(string="Rating Date", default=fields.Datetime.now, readonly=True)
    state = fields.Selection(
      [
          ("draft", "Draft"),
          ("submitted", "Submitted"),
          ("approved", "Approved"),
          ("rejected", "Rejected"),
      ],
      string="State",
      default="draft",
      required=True,
  )


    def button_draft(self):
        self.ensure_one()
        self.state = 'draft'

    def button_submitted(self):
        self.ensure_one()
        self.state = 'submitted'

    def button_approved(self):
        self.ensure_one()
        self.state = 'approved'

    def button_rejected(self):
        self.ensure_one()
        self.state = 'rejected'




