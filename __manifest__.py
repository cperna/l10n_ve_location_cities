{
    'name': 'Venezuela - Cities Location',
    'version': '20.0.1.0.0',
    'category': 'Localization',
    'summary': 'Add and load Venezuelan cities to res.country.city, integrated with contacts',
    'description': """
Venezuela - Cities Location
=========================
Adds and loads principal cities of Venezuela to the `res.country.city` model.
Extends cities with optional municipality and parish links.
Makes contacts' municipality and parish fields optional and auto-populates them when a city is selected.

Compatible with Odoo 20 and depends on the Venezuelan localization base module `l10n_ve_location`.
    """,
    'author': 'Carlos Pernalete',
    'website': 'https://github.com/binaural-dev/odoo-venezuela',
    'depends': [
        'base',
        'contacts',
        'l10n_ve_location',
    ],
    'data': [
        'views/res_country_city_views.xml',
        'views/res_partner_views.xml',
        'views/res_company_views.xml',
        'data/res_country_city_data.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
