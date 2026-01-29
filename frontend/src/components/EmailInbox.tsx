import React from 'react';
import { EmailMessage } from '../types';

interface EmailInboxProps {
    emails: EmailMessage[];
}

const EmailInbox: React.FC<EmailInboxProps> = ({ emails }) => {
    return (
        <div className="bg-white shadow overflow-hidden sm:rounded-md">
            <ul role="list" className="divide-y divide-gray-200">
                {emails.map((email) => (
                    <li key={email.id}>
                        <a href="#" className="block hover:bg-gray-50">
                            <div className="px-4 py-4 sm:px-6">
                                <div className="flex items-center justify-between">
                                    <p className="text-sm font-medium text-indigo-600 truncate">{email.from}</p>
                                    <div className="ml-2 flex-shrink-0 flex">
                                        <p className="px-2 inline-flex text-xs leading-5 font-semibold rounded-full bg-green-100 text-green-800">
                                            Inbox
                                        </p>
                                    </div>
                                </div>
                                <div className="mt-2 sm:flex sm:justify-between">
                                    <div className="sm:flex">
                                        <p className="items-center text-sm text-gray-500">
                                            {email.subject}
                                        </p>
                                    </div>
                                    <div className="mt-2 flex items-center text-sm text-gray-500 sm:mt-0">
                                        <p>
                                            {new Date(email.date).toLocaleDateString()}
                                        </p>
                                    </div>
                                </div>
                                <div className="mt-2 text-sm text-gray-700 truncate">
                                    {email.body}
                                </div>
                            </div>
                        </a>
                    </li>
                ))}
            </ul>
        </div>
    );
};

export default EmailInbox;
