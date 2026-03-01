import React from 'react';
import Link from 'next/link';

export function CustomerSidebar() {
  return (
    <div className="flex h-full flex-col py-6">
      <div className="px-6 mb-6">
        <span className="text-xl font-bold text-gray-900">NexlySol</span>
      </div>
      <nav className="flex-1 space-y-1 px-4">
        <Link href="/customer/dashboard" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Dashboard</Link>
        <Link href="/customer/api-keys" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">API Keys</Link>
        <Link href="/customer/usage" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Usage View</Link>
        <Link href="/customer/billing" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Billing</Link>
        <Link href="/customer/settings" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Settings</Link>
      </nav>
    </div>
  );
}

export function CustomerTopbar() {
  return (
    <div className="flex flex-1 items-center justify-between">
      <div className="font-medium text-gray-800">Customer Portal</div>
      <div className="flex items-center gap-4">
        <span className="text-sm text-gray-500">user@company.com</span>
        <div className="h-8 w-8 rounded-full bg-gray-800 flex items-center justify-center text-white text-sm font-bold shadow-sm">U</div>
      </div>
    </div>
  );
}
