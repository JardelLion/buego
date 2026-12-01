import { ControlPanel } from "@web/search/control_panel/control_panel"
import { patch } from "@web/core/utils/patch";

patch(ControlPanel.prototype, {
    async onClickExtrenalLink() {
        // Redireciona o browser para a página HTTP do PWA
        window.open('/buego', '_blank');
    },

    get isBuegoDashboard() {
        const modelName = this.props.resModel || this.env.model?.root?.resModel;
        return modelName === "buego.dashboard";
    }
});