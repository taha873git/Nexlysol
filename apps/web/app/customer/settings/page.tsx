import React from 'react';
import SectionHeader from "../../../components/ui/SectionHeader";
import Card from "../../../components/ui/Card";
import Input from "../../../components/ui/Input";
import Button from "../../../components/ui/Button";

export default function CustomerSettingsPage() {
  return (
    <div className="space-y-6 max-w-2xl">
      <SectionHeader title="Account Settings" description="Update your personal information." />
      <Card className="p-6 space-y-4">
        <div>
            <label className="block text-sm font-medium mb-1">Company Name</label>
            <Input defaultValue="Acme Corp" />
        </div>
        <div>
            <label className="block text-sm font-medium mb-1">Contact Email</label>
            <Input defaultValue="user@acme.com" />
        </div>
        <Button className="mt-4">Save Profile</Button>
      </Card>
    </div>
  );
}
