import React from 'react';
import SectionHeader from "../../../components/ui/SectionHeader";
import Card from "../../../components/ui/Card";

export default function AdminUsagePage() {
  return (
    <div className="space-y-6">
      <SectionHeader title="Global Usage" description="Platform-wide resource consumption." />
      <Card className="p-6 min-h-[300px] flex items-center justify-center bg-gray-50">
        <p className="text-gray-500">Usage Analytics Chart Placeholder</p>
      </Card>
    </div>
  );
}
