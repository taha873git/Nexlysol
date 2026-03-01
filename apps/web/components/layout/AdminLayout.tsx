import React from 'react';

export default function AdminLayout({ children }: { children: React.ReactNode }) {
  return (
    <div className="min-h-screen bg-gray-100 flex flex-col">
      <header className="bg-white shadow p-4 font-semibold text-lg">Admin Header</header>
      <div className="flex flex-1">
        <aside className="w-64 bg-gray-800 text-white p-4">Admin Sidebar</aside>
        <main className="flex-1 p-6">{children}</main>
      </div>
    </div>
  );
}
