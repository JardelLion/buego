import { whenReady } from "@odoo/owl";
import { mountComponent } from "@web/env";
import { BuegoApp } from "@buego/buego_app/buego";

whenReady(() => mountComponent(BuegoApp, document.body));