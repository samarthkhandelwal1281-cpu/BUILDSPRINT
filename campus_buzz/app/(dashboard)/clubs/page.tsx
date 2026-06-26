// import React from 'react';

export default function ClubsPage() {
  return (
    <div className="p-6 max-w-4xl mx-auto">
      <div className="border-b border-gray-200 pb-4 mb-6">
        <h1 className="text-3xl font-bold text-gray-800">🏛️ Club Notice Board</h1>
        <p className="text-gray-600">Official updates and announcements from verified campus groups.</p>
      </div>
      
      {/* Placeholder for Club Feed */}
      <div className="space-y-4">
        <div className="bg-white p-6 rounded-xl shadow-md border-l-4 border-indigo-600">
          <div className="flex justify-between items-start">
            <h3 className="font-bold text-xl text-gray-800">Coding Club Recruitment</h3>
            <span className="text-xs text-gray-400">2 hours ago</span>
          </div>
          <p className="text-gray-600 mt-2">Interviews for core committee members start next Monday. Prepare your DSA basics!</p>
        </div>
      </div>
    </div>
  );
}