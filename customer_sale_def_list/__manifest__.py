# -*- coding: utf-8 -*-
{
    'name': "Customer default list (tree) view in the sale module", 
    'version': '12.0.0.99.15',
    'category': 'Sales',
    'depends': ['sale'],
    'license': 'AGPL-3',
    'summary': 'Set list (tree) as a default view for customer in the Sale module',
    'description': """
Changes default view of customer to a list (tree) in the Sale module
========================================================================
    """,
    'installable': True,
    'auto_install': False,
    'author': "Labnot",
    'website': "https://labnot.com/odoo/",
    
    
    'images': [
        'images/main_screenshot.png',
        ],
    'data': [
        'views/views.xml',
    ],
}
