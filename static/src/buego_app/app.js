import { whenReady } from "@odoo/owl";
import { mountComponent } from "@web/env";
import { Root } from "@buego/buego_app/root";

whenReady(() => mountComponent(Root, document.body));