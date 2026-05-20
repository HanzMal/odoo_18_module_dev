{
    'name': 'Estate',
    'version': '1.0',
    'category': 'Real Estate',
    'summary': 'Real Estate Management',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/estate_property_views.xml',
        'views/estate_property_type_views.xml',
        'views/estate_menus.xml',
    ],
    'installable': True,
    'application': True,
}