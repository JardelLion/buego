/** @odoo-module **/
import { Component, useState} from "@odoo/owl";


export class BuegoApp extends Component {
    static template = "buego.BuegoTemplate";
    static props = {}

    setup() {
        this.state = useState({
            step: "explore", // auth | explore | publish | match | group | trip | post
            phone: "924 881 045",
            otpCode: "482910",
            otpVerified: true,
            userName: "Mateus Domingos",
            origin: "Talatona",
            destination: "Patriota",
            intentionType: "immediate",
            travelDate: "2026-12-04",
            travelTime: "07:05",
            flexMinutes: 15,
            targetSeats: 3,
            recurrenceDays: ["Seg", "Ter", "Qua", "Qui", "Sex"],
            notes: "Belas Shopping · Yango Comfort",
            matchingParams: { originRadiusKm: 1.5, destinationRadiusKm: 2.0, maxTimeDiffMin: 15, maxGroupCapacity: 4 },
            intentions: [
                {
                    id: 1,
                    publisherName: "Cláudia Sebastião",
                    rating: "4.9",
                    origin: "Talatona",
                    destination: "Patriota",
                    time: "07:05",
                    currentSeats: 2,
                    targetSeats: 3,
                    score: 96,
                    estimatedFareKz: 6000,
                    requested: false,
                },
            ],
            participants: [
                { id: 1, name: "Cláudia Sebastião", role: "organizer", state: "confirmed", paid: true },
                { id: 2, name: "Mateus Domingos", role: "passenger", state: "confirmed", paid: true },
                { id: 3, name: "Catarina António", role: "passenger", state: "accepted", paid: false },
                { id: 4, name: "Diogo Kiala", role: "passenger", state: "requested", paid: false },
            ],
            tripState: "confirmed",
            meetingPoint: "Belas Shopping · Porta Principal",
            transportService: "Yango Comfort",
            estimatedFareKz: 6000,
            finalFareKz: 6000,
            rating: { punctuality: 5, communication: 5, respect: 5, collaboration: 4 },
            incidentCategory: "delay",
            incidentDetails: "",
            incidentSent: false,
        });
    }

    setStep(step) {
        this.state.step = step;
    }

    swapRoute() {
        const prev = this.state.origin;
        this.state.origin = this.state.destination;
        this.state.destination = prev;
    }

    publishIntention(ev) {
        ev.preventDefault();
        this.state.intentions.unshift({
            id: Date.now(),
            publisherName: this.state.userName,
            rating: "4.8",
            origin: this.state.origin,
            destination: this.state.destination,
            time: this.state.travelTime,
            currentSeats: 1,
            targetSeats: Number(this.state.targetSeats),
            score: 98,
            estimatedFareKz: 6000,
            requested: false,
        });
        this.state.step = "match";
    }

    updateParticipantState(id, nextState) {
        const member = this.state.participants.find((p) => p.id === id);
        if (member) member.state = nextState;
    }

    togglePaid(id) {
        const member = this.state.participants.find((p) => p.id === id);
        if (member) member.paid = !member.paid;
    }

    get confirmedCount() {
        return Math.max(
            1,
            this.state.participants.filter((p) => p.state === "confirmed" || p.state === "accepted").length
        );
    }

    get perPersonKz() {
        const base = Number(this.state.finalFareKz || this.state.estimatedFareKz || 0);
        return Math.round(base / this.confirmedCount);
    }

    submitIncident(ev) {
        ev.preventDefault();
        if (!this.state.incidentDetails.trim()) return;
        this.state.incidentDetails = "";
        this.state.incidentSent = true;
    }
}
