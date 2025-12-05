# -*- coding: utf-8 -*-
import logging
from odoo import models

_logger = logging.getLogger(__name__)


class CalendarEvent(models.Model):
    _inherit = 'calendar.event'

    def _microsoft_values(self, fields_to_sync):
        """Normalise le payload envoyé à Microsoft en tenant compte du fuseau
        défini pour l'utilisateur Odoo courant.
        "+00:00" est supprimé pour éviter un affichage UTC dans Outlook Desktop.
        """

        values = super()._microsoft_values(fields_to_sync)

        timezone = self.env.user.tz or "UTC"

        def _normalize(payload):
            if not isinstance(payload, dict):
                return payload
            for key in ("start", "end"):
                part = payload.get(key)
                if isinstance(part, dict):
                    dt = part.get("dateTime")
                    if isinstance(dt, str):
                        for sep in ("+", "-", "Z"):
                            if sep in dt[19:]:
                                dt = dt[:19]
                                break
                        part["dateTime"] = dt
                    part["timeZone"] = timezone
            return payload

        if isinstance(values, dict):
            values = _normalize(values)
        elif isinstance(values, (list, tuple)):
            values = type(values)(_normalize(v) for v in values)

        for event in self:
            _logger.info(
                "MS-TZ-DYNAMIC: event %s -> payload: %s",
                event.id,
                values,
            )

        return values
