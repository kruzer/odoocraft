# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestDefaultView(TransactionCase):

    def test_list_is_first_view(self):
        action = self.env.ref('purchase.product_normal_action_puchased')
        first_view_type = action.views[0][1]
        self.assertIn(first_view_type, ('tree', 'list'), action.views)

    def test_action_loads_in_web_client(self):
        # to samo, co dostaje klient web przy otwarciu menu
        data = self.env['ir.actions.act_window']._for_xml_id('purchase.product_normal_action_puchased')
        self.assertIn(data['views'][0][1], ('tree', 'list'), data['views'])
