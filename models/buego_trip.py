from odoo import models, fields

class BuegoTrip(models.Model):
    _name = 'buego.trip'
    _description = 'Buego Trip'

    name = fields.Char("Name")