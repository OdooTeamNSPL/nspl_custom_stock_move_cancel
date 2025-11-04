{
    'name': 'Stock Move Cancel & Reset Actions',
    'version': '19.0.1',
    'summary': 'Cancel and Reset to Draft actions on Stock Moves for better inventory control.',

    'description': """
Stock Move: Cancel & Reset to Draft

This module improves inventory management by allowing users to:
✔ Cancel unprocessed stock moves
✔ Automatically unreserve stock
✔ Reset canceled stock moves to draft
✔ Secure operations based on state transitions

""",
    'category': 'Inventory',
    'author': 'Namah Softech Private Limited',
    'contributors': 'Mohit Nare',
    'website': 'http://namahsoftech.com/',
    'support': 'support@namahsoftech.com',
    'price': 9.99,
    'currency': 'USD',
    'license': 'LGPL-3',
    'depends': ['stock'],
    'data': [
        'views/stock_move_views.xml',
    ],
    'images': ['static/description/img/banner.png'],
    'installable': True,
    'application': False,
    'auto_install': False,
}
