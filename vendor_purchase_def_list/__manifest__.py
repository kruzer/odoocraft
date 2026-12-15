# -*- coding: utf-8 -*-
{
    'name': "Vendor list (tree) view in the purchase module", 
    'version': '14.0.0.99.14',
    'category': 'Purchases',
    'depends': ['purchase'],
    'license': 'AGPL-3',
    'summary': 'Set list (tree) as a default view for vendor in the Purchase module',
    'description': """
Changes default view of vendor to a list (tree) in the Purchase module
========================================================================
    """,
    'installable': True,
    'auto_install': False,
    'author': "Labnot",
    'website': "https://labnot.com/odoo/",
    
    
    'images': [
        'images/main_screenshot.gif',
        ],
    'data': [
        'views/views.xml',
    ],
}
