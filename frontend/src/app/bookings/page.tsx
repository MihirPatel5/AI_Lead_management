"use client";
import React from 'react';
import BookingCalendar from '../../components/BookingCalendar';

export default function BookingPage() {
    return (
        <div className="min-h-screen bg-gray-50 p-8">
            <div className="max-w-7xl mx-auto">
                <h1 className="text-2xl font-bold text-gray-900 mb-6">Calendar & Booking</h1>
                <BookingCalendar />
            </div>
        </div>
    );
}
