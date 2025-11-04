from odoo import models , api , fields
from odoo.exceptions import UserError
from markupsafe import Markup


class StockMove(models.Model):
    _inherit = 'stock.move'

    state_colored = fields.Html(string='Status', compute='_compute_state_colored', sanitize=False)

    @api.depends('state')
    def _compute_state_colored(self):
        for rec in self:
            bg_color = {
                'done': '#cce5ff',
                'available': '#d4edda',
                'partially_available': '#fff3cd',
                'cancel': '#e2e3e5',
                'waiting_availability': '#f8d7da',
                'waiting': '#f8d7da'
            }.get(rec.state, '#ffffff')
            rec.state_colored = Markup(
                f"<div style='background-color:{bg_color}; padding:2px 6px; border-radius:4px; text-align:center;'>"
                f"{rec.state}</div>")

    def action_cancel_selected_moves(self):
        cancelled = 0
        for move in self:
            if move.state not in ['done', 'cancel']:
                move._action_cancel()
                cancelled += 1
        if not cancelled:
            raise UserError("No moves were cancelled. They may already be Done or Cancelled.")

    def action_cancel_and_reset_selected_moves(self):
        updated = 0
        skipped = []

        for move in self:
            if move.state == 'done':
                skipped.append(f'{move.picking_id.name or move.reference or "Unnamed Move"} (already done)')
                continue

            if move.state != 'cancel':
                move._action_cancel()

            move.write({'state': 'draft'})
            updated += 1

        if not updated:
            raise UserError("No moves were reset. They may already be Done.")
        elif skipped:
            raise UserError(f"Some moves were skipped:\n" + '\n'.join(skipped))
