import React from 'react';
import AppShell from '../../components/layout/AppShell';
import { CustomerSidebar, CustomerTopbar } from '../../components/layout/CustomerNav';

export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <AppShell sidebar={<CustomerSidebar />} topbar={<CustomerTopbar />}>
      {children}
    </AppShell>
  );
}
