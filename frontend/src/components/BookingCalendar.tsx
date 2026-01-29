import React, { useState, useEffect } from 'react';
import { getSlots } from '../services/api';

const BookingCalendar: React.FC = () => {
    const [date, setDate] = useState(new Date().toISOString().split('T')[0]);
    const [slots, setSlots] = useState<string[]>([]);
    const [loading, setLoading] = useState(false);

    useEffect(() => {
        fetchSlots(date);
    }, [date]);

    const fetchSlots = async (selectedDate: string) => {
        setLoading(true);
        try {
            const data = await getSlots(selectedDate);
            setSlots(data);
        } catch (error) {
            console.error("Error fetching slots", error);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="bg-white shadow sm:rounded-lg p-6">
            <h3 className="text-lg leading-6 font-medium text-gray-900 mb-4">Book a Meeting</h3>
            <div className="mb-4">
                <label className="block text-sm font-medium text-gray-700">Select Date</label>
                <input
                    type="date"
                    className="mt-1 block w-full border border-gray-300 rounded-md shadow-sm py-2 px-3 focus:outline-none focus:ring-indigo-500 focus:border-indigo-500 sm:text-sm"
                    value={date}
                    onChange={(e) => setDate(e.target.value)}
                />
            </div>

            {loading ? (
                <p>Loading slots...</p>
            ) : (
                <div className="grid grid-cols-3 gap-4">
                    {slots.map((slot) => (
                        <button
                            key={slot}
                            className="bg-indigo-50 text-indigo-700 hover:bg-indigo-100 border border-indigo-200 rounded-md py-2 px-4 text-sm font-medium text-center"
                            onClick={() => alert(`Booked slot: ${slot}`)}
                        >
                            {slot}
                        </button>
                    ))}
                    {slots.length === 0 && <p className="text-gray-500 col-span-3">No slots available</p>}
                </div>
            )}
        </div>
    );
};

export default BookingCalendar;
