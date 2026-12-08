/** @odoo-module **/

import { Component, useState } from "@odoo/owl";

export class Header extends Component {
    static template = 'buego.headerTemplate'
    static props = {}

    setup(){
        this.state = useState({
            isHeader: true
        })
    }
}