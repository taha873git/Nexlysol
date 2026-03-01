import React from 'react';
import Link from 'next/link';

export function AdminSidebar() {
  return (
    <div className="flex h-full flex-col py-6">
      <div className="px-6 mb-6">
        <span className="text-xl font-bold text-gray-900">NexlySol Admin</span>
      </div>
      <nav className="flex-1 space-y-1 px-4">
        <Link href="/admin/dashboard" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Dashboard</Link>
        <Link href="/admin/accounts" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Accounts</Link>
        <Link href="/admin/plans" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Plans</Link>
        <Link href="/admin/usage" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Global Usage</Link>
        <Link href="/admin/settings" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Settings</Link>
      </nav>
    </div>
  );
}

export function AdminTopbar() {
  return (
    <div className="flex flex-1 items-center justify-between">
      <div className="font-medium text-gray-800">Admin Portal</div>
      <div className="flex items-center gap-4">
        <span className="text-sm text-gray-500">admin@nexlysol.com</span>
        <div className="h-8 w-8 rounded-full bg-blue-600 flex items-center justify-center text-white text-sm font-bold shadow-sm">AD</div>
      </div>
    </div>
  );
}
