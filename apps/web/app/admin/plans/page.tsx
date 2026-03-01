import React from 'react';
import SectionHeader from "../../../components/ui/SectionHeader";
import Card from "../../../components/ui/Card";
import Button from "../../../components/ui/Button";

export default function AdminPlansPage() {
  return (
    <div className="space-y-6">
      <SectionHeader title="Plans" description="Configure subscription tiers and pricing.">
        <Button>Create Plan</Button>
      </SectionHeader>
      <div className="grid gap-6 md:grid-cols-3">
        <Card className="p-6">
            <h3 className="font-bold text-lg">Starter</h3>
            <p className="text-gray-500 mt-2">$49 / mo</p>
            <Button variant="secondary" className="mt-4 w-full">Edit Plan</Button>
        </Card>
        <Card className="p-6">
            <h3 className="font-bold text-lg">Pro</h3>
            <p className="text-gray-500 mt-2">$199 / mo</p>
            <Button variant="secondary" className="mt-4 w-full">Edit Plan</Button>
        </Card>
        <Card className="p-6">
            <h3 className="font-bold text-lg">Enterprise</h3>
            <p className="text-gray-500 mt-2">Custom</p>
            <Button variant="secondary" className="mt-4 w-full">Edit Plan</Button>
        </Card>
      </div>
    </div>
  );
}
