// import React from 'react';

export default function ChatRoomPage({ params }: { params: { roomId: string } }) {
  return (
    <div className="flex flex-col h-[85vh] bg-gray-50 rounded-xl shadow-inner max-w-3xl mx-auto border border-gray-200 overflow-hidden">
      {/* Chat Header */}
      <div className="bg-white px-6 py-4 border-b border-gray-200 flex justify-between items-center">
        <div>
          <h2 className="text-xl font-bold text-gray-800">Room: #{params.roomId}</h2>
          <p className="text-xs text-green-500 flex items-center gap-1">● Active Room</p>
        </div>
      </div>

      {/* Messages Area */}
      <div className="flex-1 p-6 overflow-y-auto space-y-4">
        <div className="bg-white p-3 rounded-lg shadow-sm max-w-xs border border-gray-100">
          <p className="text-xs font-semibold text-indigo-600">User_101</p>
          <p className="text-sm text-gray-700">Hey, anyone interested in a food split for dinner tonight?</p>
        </div>
      </div>

      {/* Chat Input */}
      <div className="p-4 bg-white border-t border-gray-200 flex gap-2">
        <input 
          type="text" 
          placeholder="Type a message..." 
          className="flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500"
        />
        <button className="bg-indigo-600 text-white px-4 py-2 rounded-lg font-semibold hover:bg-indigo-700 transition">
          Send
        </button>
      </div>
    </div>
  );
}