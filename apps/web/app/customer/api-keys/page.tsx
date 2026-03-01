import React from 'react';
import SectionHeader from "../../../components/ui/SectionHeader";
import Button from "../../../components/ui/Button";
import { Table, TableHeader, TableBody, TableRow, TableHead, TableCell } from "../../../components/ui/Table";

export default function CustomerApiKeysPage() {
  return (
    <div className="space-y-6">
      <SectionHeader title="API Keys" description="Manage your API tokens.">
        <Button>Generate New Key</Button>
      </SectionHeader>
      <Table>
        <TableHeader>
          <TableRow>
            <TableHead>Key Name</TableHead>
            <TableHead>Prefix</TableHead>
            <TableHead>Created</TableHead>
            <TableHead>Actions</TableHead>
          </TableRow>
        </TableHeader>
        <TableBody>
          <TableRow>
            <TableCell className="font-medium">Production Setup</TableCell>
            <TableCell className="font-mono text-gray-500 text-xs">sk_live_1234...</TableCell>
            <TableCell>Oct 12, 2026</TableCell>
            <TableCell><Button variant="ghost" className="text-sm text-red-600 hover:text-red-700 hover:bg-red-50">Revoke</Button></TableCell>
          </TableRow>
          <TableRow>
            <TableCell className="font-medium">Development Core</TableCell>
            <TableCell className="font-mono text-gray-500 text-xs">sk_test_5678...</TableCell>
            <TableCell>Oct 14, 2026</TableCell>
            <TableCell><Button variant="ghost" className="text-sm text-red-600 hover:text-red-700 hover:bg-red-50">Revoke</Button></TableCell>
          </TableRow>
        </TableBody>
      </Table>
    </div>
  );
}
