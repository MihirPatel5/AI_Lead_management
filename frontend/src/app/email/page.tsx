"use client";
import React, { useEffect, useState } from 'react';
import EmailInbox from '../../components/EmailInbox';
import { getInbox } from '../../services/api';
import { EmailMessage } from '../../types';

export default function EmailPage() {
    const [emails, setEmails] = useState<EmailMessage[]>([]);

    useEffect(() => {
        getInbox().then(setEmails).catch(console.error);
    }, []);

    return (
        <div className="min-h-screen bg-gray-50 p-8">
            <div className="max-w-7xl mx-auto">
                <h1 className="text-2xl font-bold text-gray-900 mb-6">Inbox</h1>
                <EmailInbox emails={emails} />
            </div>
        </div>
    );
}
