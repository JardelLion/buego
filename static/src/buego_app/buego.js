/** @odoo-module **/
import { Component, useState} from "@odoo/owl";
import { Header } from "@buego/buego_app/components/header/header";


export class BuegoApp extends Component {
    static template = "buego.BuegoTemplate";
    static props = {}
    static components = {
        Header
    }

    setup() {

    }
}
