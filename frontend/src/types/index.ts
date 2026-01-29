export interface Lead {
    id: string;
    name: string;
    email?: string;
    phone?: string;
    status: string;
    notes?: string;
    created_at: string;
}

export interface LeadCreate {
    name: string;
    email?: string;
    phone?: string;
    status?: string;
    notes?: string;
}

export interface EmailMessage {
    id: string;
    from: string;
    subject: string;
    body: string;
    date: string;
}

export interface BookingSlot {
    time: string;
}

