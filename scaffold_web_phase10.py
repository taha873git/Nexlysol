import os
import textwrap

base_dir = "c:/Users/LENOVO/Desktop/nexlysol/apps/web"

directories = [
    "components/ui",
    "components/layout",
]

files = {
    "components/ui/Button.tsx": textwrap.dedent("""\
        import React from 'react';

        interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
          variant?: 'primary' | 'secondary' | 'ghost';
        }

        export default function Button({ children, variant = 'primary', className = '', ...props }: ButtonProps) {
          const baseStyles = 'inline-flex items-center justify-center rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-blue-500 disabled:pointer-events-none disabled:opacity-50 h-9 px-4 py-2';
          
          const variants = {
            primary: 'bg-blue-600 text-white hover:bg-blue-700 shadow-sm',
            secondary: 'bg-white text-gray-900 border border-gray-200 hover:bg-gray-100 shadow-sm',
            ghost: 'hover:bg-gray-100 hover:text-gray-900 text-gray-600',
          };

          return (
            <button className={`${baseStyles} ${variants[variant]} ${className}`} {...props}>
              {children}
            </button>
          );
        }
    """),
    "components/ui/Card.tsx": textwrap.dedent("""\
        import React from 'react';

        export default function Card({ children, className = '' }: { children: React.ReactNode; className?: string }) {
          return (
            <div className={`rounded-xl border border-gray-200 bg-white text-gray-950 shadow-sm ${className}`}>
              {children}
            </div>
          );
        }
    """),
    "components/ui/Input.tsx": textwrap.dedent("""\
        import React from 'react';

        export default function Input({ className = '', ...props }: React.InputHTMLAttributes<HTMLInputElement>) {
          return (
            <input
              className={`flex h-9 w-full rounded-md border border-gray-200 bg-transparent px-3 py-1 text-sm shadow-sm transition-colors file:border-0 file:bg-transparent file:text-sm file:font-medium placeholder:text-gray-500 focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-blue-500 disabled:cursor-not-allowed disabled:opacity-50 ${className}`}
              {...props}
            />
          );
        }
    """),
    "components/ui/Badge.tsx": textwrap.dedent("""\
        import React from 'react';

        export default function Badge({ children, variant = 'default', className = '' }: { children: React.ReactNode; variant?: 'default' | 'success' | 'warning' | 'error'; className?: string }) {
          const variants = {
            default: 'bg-gray-100 text-gray-800',
            success: 'bg-green-100 text-green-800',
            warning: 'bg-yellow-100 text-yellow-800',
            error: 'bg-red-100 text-red-800',
          };
          
          return (
            <span className={`inline-flex items-center rounded-full px-2.5 py-0.5 text-xs font-semibold transition-colors focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 ${variants[variant]} ${className}`}>
              {children}
            </span>
          );
        }
    """),
    "components/ui/SectionHeader.tsx": textwrap.dedent("""\
        import React from 'react';

        export default function SectionHeader({ title, description, children }: { title: string; description?: string; children?: React.ReactNode }) {
          return (
            <div className="flex items-center justify-between pb-4 mb-4 border-b border-gray-200">
              <div>
                <h2 className="text-2xl font-bold tracking-tight text-gray-900">{title}</h2>
                {description && <p className="text-sm text-gray-500 mt-1">{description}</p>}
              </div>
              {children && <div className="flex items-center space-x-2">{children}</div>}
            </div>
          );
        }
    """),
    "components/layout/AppShell.tsx": textwrap.dedent("""\
        import React from 'react';

        export default function AppShell({ sidebar, topbar, children }: { sidebar: React.ReactNode; topbar: React.ReactNode; children: React.ReactNode }) {
          return (
            <div className="flex h-screen overflow-hidden bg-gray-50">
              {/* Sidebar */}
              <aside className="hidden w-64 overflow-y-auto border-r border-gray-200 bg-white md:block lg:block">
                {sidebar}
              </aside>
              
              <div className="flex flex-1 flex-col overflow-hidden">
                {/* Topbar */}
                <header className="flex h-16 shrink-0 items-center border-b border-gray-200 bg-white px-6 shadow-sm">
                  {topbar}
                </header>
                
                {/* Main Content */}
                <main className="flex-1 overflow-y-auto p-6 md:p-8">
                  <div className="mx-auto max-w-7xl">
                    {children}
                  </div>
                </main>
              </div>
            </div>
          );
        }
    """),
    "components/layout/AdminNav.tsx": textwrap.dedent("""\
        import React from 'react';

        export function AdminSidebar() {
          return (
            <div className="flex h-full flex-col py-6">
              <div className="px-6 mb-6">
                <span className="text-xl font-bold text-gray-900">NexlySol Admin</span>
              </div>
              <nav className="flex-1 space-y-1 px-4">
                <a href="/admin" className="bg-blue-50 text-blue-700 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Dashboard</a>
                <a href="#" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Users</a>
                <a href="#" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Settings</a>
              </nav>
            </div>
          );
        }

        export function AdminTopbar() {
          return (
            <div className="flex flex-1 items-center justify-between">
              <div className="font-medium text-gray-800">Admin Portal</div>
              <div className="flex items-center gap-4">
                <span className="text-sm text-gray-500">admin@nexlysol.com</span>
                <div className="h-8 w-8 rounded-full bg-blue-600 flex items-center justify-center text-white text-sm font-bold shadow-sm">AD</div>
              </div>
            </div>
          );
        }
    """),
    "components/layout/CustomerNav.tsx": textwrap.dedent("""\
        import React from 'react';

        export function CustomerSidebar() {
          return (
            <div className="flex h-full flex-col py-6">
              <div className="px-6 mb-6">
                <span className="text-xl font-bold text-gray-900">NexlySol</span>
              </div>
              <nav className="flex-1 space-y-1 px-4">
                <a href="/customer" className="bg-blue-50 text-blue-700 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Overview</a>
                <a href="#" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">API Keys</a>
                <a href="#" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Billing</a>
              </nav>
            </div>
          );
        }

        export function CustomerTopbar() {
          return (
            <div className="flex flex-1 items-center justify-between">
              <div className="font-medium text-gray-800">Customer Portal</div>
              <div className="flex items-center gap-4">
                <span className="text-sm text-gray-500">user@company.com</span>
                <div className="h-8 w-8 rounded-full bg-gray-800 flex items-center justify-center text-white text-sm font-bold shadow-sm">U</div>
              </div>
            </div>
          );
        }
    """),
    "app/globals.css": textwrap.dedent("""\
        @tailwind base;
        @tailwind components;
        @tailwind utilities;

        @layer base {
          :root {
            --background: 0 0% 100%;
            --foreground: 222.2 84% 4.9%;
          }
          body {
            @apply bg-gray-50 text-gray-900 antialiased;
          }
        }
    """),
    "app/admin/layout.tsx": textwrap.dedent("""\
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
    """),
    "app/customer/layout.tsx": textwrap.dedent("""\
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
    """),
    "app/admin/page.tsx": textwrap.dedent("""\
        import SectionHeader from "../../components/ui/SectionHeader";
        import Card from "../../components/ui/Card";
        import Button from "../../components/ui/Button";

        export default function AdminPage() {
          return (
            <div className="space-y-6">
              <SectionHeader 
                title="Dashboard" 
                description="Overview of system performance and activity."
              >
                <Button variant="secondary">Export Report</Button>
                <Button>Create User</Button>
              </SectionHeader>
              
              <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
                <Card className="p-6">
                  <h3 className="text-sm font-medium text-gray-500">Total Users</h3>
                  <p className="text-3xl font-bold mt-2">1,248</p>
                </Card>
                <Card className="p-6">
                  <h3 className="text-sm font-medium text-gray-500">Active Instances</h3>
                  <p className="text-3xl font-bold mt-2">42</p>
                </Card>
                <Card className="p-6">
                  <h3 className="text-sm font-medium text-gray-500">System Status</h3>
                  <p className="text-3xl font-bold mt-2 text-green-600">Healthy</p>
                </Card>
              </div>
            </div>
          );
        }
    """),
    "app/customer/page.tsx": textwrap.dedent("""\
        import SectionHeader from "../../components/ui/SectionHeader";
        import Card from "../../components/ui/Card";
        import Button from "../../components/ui/Button";
        import Badge from "../../components/ui/Badge";

        export default function CustomerPage() {
          return (
            <div className="space-y-6">
              <SectionHeader 
                title="Overview" 
                description="Welcome to your NexlySol dashboard."
              >
                <Button>Generate API Key</Button>
              </SectionHeader>
              
              <div className="grid gap-6 md:grid-cols-2">
                <Card className="p-6">
                  <div className="flex justify-between items-start">
                    <div>
                      <h3 className="text-sm font-medium text-gray-500">Current Plan</h3>
                      <p className="text-2xl font-bold mt-1">Pro Tier</p>
                    </div>
                    <Badge variant="success">Active</Badge>
                  </div>
                  <div className="mt-6">
                    <Button variant="secondary" className="w-full">Manage Billing</Button>
                  </div>
                </Card>
                
                <Card className="p-6">
                  <h3 className="text-sm font-medium text-gray-500">API Usage (This Month)</h3>
                  <p className="text-2xl font-bold mt-1">45,231 <span className="text-sm font-normal text-gray-500">/ 100k tokens</span></p>
                  <div className="mt-4 h-2 w-full bg-gray-100 rounded-full overflow-hidden">
                    <div className="h-full bg-blue-600 w-[45%] rounded-full"></div>
                  </div>
                </Card>
              </div>
            </div>
          );
        }
    """),
}

for d in directories:
    os.makedirs(os.path.join(base_dir, d), exist_ok=True)

for f, content in files.items():
    with open(os.path.join(base_dir, f), "w", encoding="utf-8") as file:
        file.write(content)

print("saas UI foundation generated")
