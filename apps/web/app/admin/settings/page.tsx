import React from 'react';
import SectionHeader from "../../../components/ui/SectionHeader";
import Card from "../../../components/ui/Card";
import Input from "../../../components/ui/Input";
import Button from "../../../components/ui/Button";

export default function AdminSettingsPage() {
  return (
    <div className="space-y-6 max-w-2xl">
      <SectionHeader title="Settings" description="Platform configuration." />
      <Card className="p-6 space-y-4">
        <div>
            <label className="block text-sm font-medium mb-1">Platform Name</label>
            <Input defaultValue="NexlySol" />
        </div>
        <div>
            <label className="block text-sm font-medium mb-1">Support Email</label>
            <Input defaultValue="support@nexlysol.com" />
        </div>
        <Button className="mt-4">Save Changes</Button>
      </Card>
    </div>
  );
}
