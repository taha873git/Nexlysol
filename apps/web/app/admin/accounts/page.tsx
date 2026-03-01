import React from 'react';
import SectionHeader from "../../../components/ui/SectionHeader";
import Button from "../../../components/ui/Button";
import Badge from "../../../components/ui/Badge";
import { Table, TableHeader, TableBody, TableRow, TableHead, TableCell } from "../../../components/ui/Table";

export default function AdminAccountsPage() {
  return (
    <div className="space-y-6">
      <SectionHeader title="Accounts" description="Manage customer accounts and subscriptions.">
        <Button>Add Account</Button>
      </SectionHeader>
      <Table>
        <TableHeader>
          <TableRow>
            <TableHead>Account Name</TableHead>
            <TableHead>Plan</TableHead>
            <TableHead>Status</TableHead>
            <TableHead>Actions</TableHead>
          </TableRow>
        </TableHeader>
        <TableBody>
          <TableRow>
            <TableCell className="font-medium">Acme Corp</TableCell>
            <TableCell>Enterprise</TableCell>
            <TableCell><Badge variant="success">Active</Badge></TableCell>
            <TableCell><Button variant="ghost" className="text-sm">Manage</Button></TableCell>
          </TableRow>
          <TableRow>
            <TableCell className="font-medium">Globex Inc</TableCell>
            <TableCell>Pro</TableCell>
            <TableCell><Badge variant="warning">Past Due</Badge></TableCell>
            <TableCell><Button variant="ghost" className="text-sm">Manage</Button></TableCell>
          </TableRow>
        </TableBody>
      </Table>
    </div>
  );
}
