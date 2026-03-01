import React from 'react';

export default function PlaceholderCard({ title, description }: { title: string; description: string }) {
  return (
    <div className="border rounded-lg shadow-sm p-6 bg-white overflow-hidden">
      <h3 className="text-xl font-semibold mb-2">{title}</h3>
      <p className="text-gray-600">{description}</p>
    </div>
  );
}
