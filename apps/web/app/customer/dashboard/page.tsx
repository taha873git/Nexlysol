import React from 'react';
import SectionHeader from "../../../components/ui/SectionHeader";
import Card from "../../../components/ui/Card";
import Badge from "../../../components/ui/Badge";
import Button from "../../../components/ui/Button";

export default function CustomerDashboardPage() {
  return (
    <div className="space-y-6">
      <SectionHeader title="Overview" description="Welcome back to NexlySol." />
      <div className="grid gap-6 md:grid-cols-2">
        <Card className="p-6 flex flex-col justify-between">
          <div>
            <h3 className="text-gray-500 text-sm font-medium mb-1">Current Plan</h3>
            <div className="flex items-center gap-3">
                <span className="text-2xl font-bold">Pro Tier</span>
                <Badge variant="success">Active</Badge>
            </div>
          </div>
          <Button variant="secondary" className="mt-6 w-full">Upgrade Plan</Button>
        </Card>
        <Card className="p-6">
          <h3 className="text-gray-500 text-sm font-medium mb-1">API Usage</h3>
          <div className="mt-2 text-2xl font-bold">12,450 <span className="text-sm font-normal text-gray-500">/ 50,000 reqs</span></div>
          <div className="mt-4 h-2 w-full bg-gray-100 rounded-full overflow-hidden">
            <div className="h-full bg-blue-600 w-[25%] rounded-full"></div>
          </div>
        </Card>
      </div>
    </div>
  );
}
