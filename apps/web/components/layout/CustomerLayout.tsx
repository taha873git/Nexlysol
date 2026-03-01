import React from 'react';

export default function CustomerLayout({ children }: { children: React.ReactNode }) {
  return (
    <div className="min-h-screen bg-white flex flex-col">
      <header className="bg-blue-600 text-white p-4 font-semibold text-lg">Customer Header</header>
      <main className="flex-1 p-6">{children}</main>
      <footer className="bg-gray-100 p-4 text-center text-sm text-gray-500">Customer Footer</footer>
    </div>
  );
}
