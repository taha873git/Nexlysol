import React from 'react';
import SectionHeader from "../../../components/ui/SectionHeader";
import Card from "../../../components/ui/Card";
import Button from "../../../components/ui/Button";
import Badge from "../../../components/ui/Badge";
import { Table, TableHeader, TableBody, TableRow, TableHead, TableCell } from "../../../components/ui/Table";

export default function CustomerBillingPage() {
  return (
    <div className="space-y-6">
      <SectionHeader title="Billing" description="Invoices and payment methods." />

      <Card className="p-6 flex justify-between items-center bg-gray-50 mb-8">
        <div>
            <h3 className="font-medium">Payment Method</h3>
            <p className="text-gray-500 text-sm mt-1">Visa ending in 4242</p>
        </div>
        <Button variant="secondary">Update</Button>
      </Card>

      <h3 className="text-lg font-bold mb-4">Invoice History</h3>
      <Table>
        <TableHeader>
          <TableRow>
            <TableHead>Invoice date</TableHead>
            <TableHead>Amount</TableHead>
            <TableHead>Status</TableHead>
            <TableHead>Download</TableHead>
          </TableRow>
        </TableHeader>
        <TableBody>
          <TableRow>
            <TableCell>Oct 1, 2026</TableCell>
            <TableCell>$199.00</TableCell>
            <TableCell><Badge variant="success">Paid</Badge></TableCell>
            <TableCell><a href="#" className="font-medium text-blue-600 hover:underline">PDF</a></TableCell>
          </TableRow>
          <TableRow>
            <TableCell>Sep 1, 2026</TableCell>
            <TableCell>$199.00</TableCell>
            <TableCell><Badge variant="success">Paid</Badge></TableCell>
            <TableCell><a href="#" className="font-medium text-blue-600 hover:underline">PDF</a></TableCell>
          </TableRow>
        </TableBody>
      </Table>
    </div>
  );
}
