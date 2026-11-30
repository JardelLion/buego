from odoo import models, fields, api

class BueGoDashboard(models.Model):
    _name = 'buego.dashboard'
    _description = fields.Char("Buego Dashboard")

    name = fields.Char()
