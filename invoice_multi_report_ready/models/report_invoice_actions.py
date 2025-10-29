# -*- coding: utf-8 -*-
from odoo import models

class AccountMovePrintActions(models.Model):
    _inherit = 'account.move'

    def action_print_a4(self):
        self.ensure_one()
        return self.env.ref('invoice_multi_report.report_invoice_a4').report_action(self)

    def action_print_ticket(self):
        self.ensure_one()
        return self.env.ref('invoice_multi_report.report_invoice_ticket').report_action(self)
