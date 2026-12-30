import publicKiosk from "@hr_attendance/public_kiosk/public_kiosk_app";
import { patch } from "@web/core/utils/patch";
import { rpc } from "@web/core/network/rpc";

patch(publicKiosk.kioskAttendanceApp.prototype, {
    async onManualSelection(employeeId, pin) {
        if (this.asistenciaElegida) {
            return super.onManualSelection(employeeId, pin);
        }
        this.mostrarOpciones({ employee_id: employeeId, pin_code: pin });
    },
    async onBarcodeScanned(barcode) {
        if (this.asistenciaElegida) {
            return super.onBarcodeScanned(barcode);
        }
        if (this.state.active_display === "main") {
            this.mostrarOpciones({ barcode });
        }
    },
    mostrarOpciones(datos) {
        clearTimeout(this.paroTimer);
        this.pendiente = datos;
        this.state.mensajeParo = "";
        this.state.active_display = "paro";
        this.paroTimer = setTimeout(() => this.cerrarParo(), 30000);
    },
    cerrarParo() {
        clearTimeout(this.paroTimer);
        this.pendiente = null;
        if (this.state.active_display === "paro") {
            this.kioskReturn();
        }
    },
    async reportarParo() {
        const datos = this.pendiente;
        if (!datos) {
            return;
        }
        this.pendiente = null;
        clearTimeout(this.paroTimer);
        const res = await rpc("/paro_tecnico/reportar", { token: this.props.token, ...datos });
        if (res.ok) {
            this.state.mensajeParo = `${res.name}: reporte recibido. Mantente disponible por si te llaman.`;
            this.paroTimer = setTimeout(() => this.cerrarParo(), 5000);
        } else {
            this.displayNotification("No se pudo registrar. Revisa tu gafete o PIN.");
            this.cerrarParo();
        }
    },
    async registrarAsistencia() {
        const datos = this.pendiente;
        if (!datos) {
            return;
        }
        clearTimeout(this.paroTimer);
        this.pendiente = null;
        this.cerrarParo();
        this.state.active_display = "main";
        this.asistenciaElegida = true;
        try {
            if (datos.barcode) {
                await super.onBarcodeScanned(datos.barcode);
            } else {
                await super.onManualSelection(datos.employee_id, datos.pin_code);
            }
        } finally {
            this.asistenciaElegida = false;
        }
    },
});
