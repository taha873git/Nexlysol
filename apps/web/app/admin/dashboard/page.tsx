import React from 'react';
import SectionHeader from "../../../components/ui/SectionHeader";
import Card from "../../../components/ui/Card";

export default function AdminDashboardPage() {
  return (
    <div className="space-y-6">
      <SectionHeader title="Dashboard" description="System overview and key metrics." />
      <div className="grid gap-6 md:grid-cols-3">
        <Card className="p-6"><h3 className="text-gray-500 text-sm">Total Accounts</h3><p className="text-2xl font-bold mt-2">1,204</p></Card>
        <Card className="p-6"><h3 className="text-gray-500 text-sm">Active Subscriptions</h3><p className="text-2xl font-bold mt-2">892</p></Card>
        <Card className="p-6"><h3 className="text-gray-500 text-sm">Monthly Revenue</h3><p className="text-2xl font-bold mt-2">$42,500</p></Card>
      </div>
    </div>
  );
}
