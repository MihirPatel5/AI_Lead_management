import { Lead, LeadCreate } from "../types";

const API_URL = "http://127.0.0.1:8001";

export const getLeads = async (): Promise<Lead[]> => {
    const res = await fetch(`${API_URL}/leads/`);
    if (!res.ok) throw new Error("Failed to fetch leads");
    return res.json();
}

export const createLead = async (lead: LeadCreate): Promise<Lead> => {
    const res = await fetch(`${API_URL}/leads/`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify(lead),
    });
    if (!res.ok) throw new Error("Failed to create lead");
    return res.json();
}

export const getInbox = async (): Promise<import('../types').EmailMessage[]> => {
    const res = await fetch(`${API_URL}/email/inbox`);
    if (!res.ok) throw new Error("Failed to fetch inbox");
    return res.json();
};

export const getSlots = async (date: string): Promise<string[]> => {
    const res = await fetch(`${API_URL}/bookings/slots?date=${date}`);
    if (!res.ok) throw new Error("Failed to fetch slots");
    return res.json();
};

export const getStats = async (): Promise<any> => {
    const res = await fetch(`${API_URL}/analytics/stats`);
    if (!res.ok) throw new Error("Failed to fetch stats");
    return res.json();
};
