import React from 'react';
import AppShell from '../../components/layout/AppShell';
import { AdminSidebar, AdminTopbar } from '../../components/layout/AdminNav';

export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <AppShell sidebar={<AdminSidebar />} topbar={<AdminTopbar />}>
      {children}
    </AppShell>
  );
}
