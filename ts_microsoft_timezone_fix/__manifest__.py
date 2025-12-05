# -*- coding: utf-8 -*-
{
    "name": "Microsoft Calendar – Fix Timezone / Correction de fuseau horaire",
    "version": "17.0.1.0.0",
    "author": "Tripode-services",
    "website": "https://www.tripode-services.fr",
    "category": "Productivity",
    "summary": "Ensure correct timezone synchronization with Microsoft Outlook / Synchronisation correcte du fuseau horaire avec Microsoft Outlook.",
    "summary_fr_FR": "Synchronisation correcte du fuseau horaire avec Microsoft Outlook.",
    "summary_en_US": "Ensure correct timezone synchronization with Microsoft Outlook.",
    "description": """
Microsoft Calendar – Fix Timezone / Correction de fuseau horaire

FR:
Force la transmission du fuseau horaire Europe/Paris (ou défini dans Odoo)
vers Microsoft Outlook afin d'éviter les affichages UTC lors de l'édition
des événements synchronisés.

EN:
Force the transmission of the Europe/Paris timezone (or the timezone set
in Odoo) to Microsoft Outlook to avoid UTC display issues when editing
synchronized calendar events.
    """,
    "depends": ["microsoft_calendar"],
    "data": [
        # pas de données XML pour ce module
    ],
    "installable": True,
    "application": False,
    "price": 10,
    "currency": "EUR",
    "license": "OPL-1",
    "images": ["static/description/cover.png"],
}
