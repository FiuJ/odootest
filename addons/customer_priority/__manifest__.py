{
    'name': 'Customer Priority',
    'version': '1.0',
    'category': 'Sales',
    'summary': 'Add Customer Priority field to Contacts and Sales Orders',
    'depends': ['sale', 'contacts'],
    'data': [
        'views/res_partner_views.xml',
        'views/sale_order_views.xml',
    ],
    'installable': True,
    'auto_install': False,
}