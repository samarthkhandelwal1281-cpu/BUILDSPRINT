// import React from 'react';

export default function CalendarPage() {
  return (
    <div className="p-6 max-w-4xl mx-auto">
      <h1 className="text-3xl font-bold text-gray-800 mb-2">📅 Campus Events Calendar</h1>
      <p className="text-gray-600 mb-6">Stay updated with the latest workshops, tech fests, and cultural events.</p>
      
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {/* Calendar View Area */}
        <div className="md:col-span-1 bg-white p-4 rounded-xl shadow-md border border-gray-100">
          <p className="text-center text-gray-400 py-12">[Calendar Component UI Goes Here]</p>
        </div>
        
        {/* Events List Area */}
        <div className="md:col-span-2 space-y-4">
          <div className="bg-white p-4 rounded-xl shadow-md border border-gray-100">
            <span className="bg-indigo-100 text-indigo-800 text-xs font-semibold px-2.5 py-0.5 rounded">Tech Club</span>
            <h3 className="text-lg font-bold mt-2">Hackathon 2026</h3>
            <p className="text-gray-500 text-sm">Venue: Main Audi | Time: 10:00 AM</p>
          </div>
        </div>
      </div>
    </div>
  );
}