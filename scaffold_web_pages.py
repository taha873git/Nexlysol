import os
import textwrap

base_dir = "c:/Users/LENOVO/Desktop/nexlysol/apps/web"

directories = [
    "components/ui",
    "app/admin/dashboard",
    "app/admin/accounts",
    "app/admin/plans",
    "app/admin/usage",
    "app/admin/settings",
    "app/customer/dashboard",
    "app/customer/api-keys",
    "app/customer/usage",
    "app/customer/billing",
    "app/customer/settings",
    "app/auth/login",
    "app/auth/signup",
]

files = {
    "components/ui/Table.tsx": textwrap.dedent("""\
        import React from 'react';

        export function Table({ children, className = '' }: { children: React.ReactNode; className?: string }) {
          return (
            <div className={`w-full overflow-hidden overflow-x-auto border border-gray-200 rounded-lg ${className}`}>
              <table className="w-full text-left text-sm whitespace-nowrap">
                {children}
              </table>
            </div>
          );
        }

        export function TableHeader({ children }: { children: React.ReactNode }) {
          return <thead className="bg-gray-50 border-b border-gray-200">{children}</thead>;
        }

        export function TableBody({ children }: { children: React.ReactNode }) {
          return <tbody className="divide-y divide-gray-200 bg-white">{children}</tbody>;
        }

        export function TableRow({ children }: { children: React.ReactNode }) {
          return <tr className="hover:bg-gray-50 transition-colors">{children}</tr>;
        }

        export function TableHead({ children, className = '' }: { children: React.ReactNode; className?: string }) {
          return <th className={`px-6 py-3 font-semibold text-gray-900 ${className}`}>{children}</th>;
        }

        export function TableCell({ children, className = '' }: { children: React.ReactNode; className?: string }) {
          return <td className={`px-6 py-4 text-gray-700 ${className}`}>{children}</td>;
        }
    """),

    # Update AdminNav links
    "components/layout/AdminNav.tsx": textwrap.dedent("""\
        import React from 'react';
        import Link from 'next/link';

        export function AdminSidebar() {
          return (
            <div className="flex h-full flex-col py-6">
              <div className="px-6 mb-6">
                <span className="text-xl font-bold text-gray-900">NexlySol Admin</span>
              </div>
              <nav className="flex-1 space-y-1 px-4">
                <Link href="/admin/dashboard" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Dashboard</Link>
                <Link href="/admin/accounts" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Accounts</Link>
                <Link href="/admin/plans" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Plans</Link>
                <Link href="/admin/usage" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Global Usage</Link>
                <Link href="/admin/settings" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Settings</Link>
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

    # Update CustomerNav links
    "components/layout/CustomerNav.tsx": textwrap.dedent("""\
        import React from 'react';
        import Link from 'next/link';

        export function CustomerSidebar() {
          return (
            <div className="flex h-full flex-col py-6">
              <div className="px-6 mb-6">
                <span className="text-xl font-bold text-gray-900">NexlySol</span>
              </div>
              <nav className="flex-1 space-y-1 px-4">
                <Link href="/customer/dashboard" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Dashboard</Link>
                <Link href="/customer/api-keys" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">API Keys</Link>
                <Link href="/customer/usage" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Usage View</Link>
                <Link href="/customer/billing" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Billing</Link>
                <Link href="/customer/settings" className="text-gray-600 hover:bg-gray-50 hover:text-gray-900 group flex items-center rounded-md px-2 py-2 text-sm font-medium">Settings</Link>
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

    # Admin Pages
    "app/admin/dashboard/page.tsx": textwrap.dedent("""\
        import React from 'react';
        import SectionHeader from "../../../components/ui/SectionHeader";
        import Card from "../../../components/ui/Card";

        export default function AdminDashboardPage() {
          return (
            <div className="space-y-6">
              <SectionHeader title="Dashboard" description="System overview and key metrics." />
              <div className="grid gap-6 md:grid-cols-3">
                <Card className="p-6"><h3 className="text-gray-500 text-sm">Total Accounts</h3><p className="text-2xl font-bold mt-2">1,204</p></Card>
                <Card className="p-6"><h3 className="text-gray-500 text-sm">Active Subscriptions</h3><p className="text-2xl font-bold mt-2">892</p></Card>
                <Card className="p-6"><h3 className="text-gray-500 text-sm">Monthly Revenue</h3><p className="text-2xl font-bold mt-2">$42,500</p></Card>
              </div>
            </div>
          );
        }
    """),
    
    "app/admin/page.tsx": textwrap.dedent("""\
        import { redirect } from 'next/navigation';
        export default function AdminIndex() {
            redirect('/admin/dashboard');
        }
    """),
    
    "app/admin/accounts/page.tsx": textwrap.dedent("""\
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
    """),
    "app/admin/plans/page.tsx": textwrap.dedent("""\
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
    """),
    "app/admin/usage/page.tsx": textwrap.dedent("""\
        import React from 'react';
        import SectionHeader from "../../../components/ui/SectionHeader";
        import Card from "../../../components/ui/Card";

        export default function AdminUsagePage() {
          return (
            <div className="space-y-6">
              <SectionHeader title="Global Usage" description="Platform-wide resource consumption." />
              <Card className="p-6 min-h-[300px] flex items-center justify-center bg-gray-50">
                <p className="text-gray-500">Usage Analytics Chart Placeholder</p>
              </Card>
            </div>
          );
        }
    """),
    "app/admin/settings/page.tsx": textwrap.dedent("""\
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
    """),

    # Customer Pages
    "app/customer/dashboard/page.tsx": textwrap.dedent("""\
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
    """),
    
    "app/customer/page.tsx": textwrap.dedent("""\
        import { redirect } from 'next/navigation';
        export default function CustomerIndex() {
            redirect('/customer/dashboard');
        }
    """),
    
    "app/customer/api-keys/page.tsx": textwrap.dedent("""\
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
    """),
    "app/customer/usage/page.tsx": textwrap.dedent("""\
        import React from 'react';
        import SectionHeader from "../../../components/ui/SectionHeader";
        import Card from "../../../components/ui/Card";

        export default function CustomerUsagePage() {
          return (
            <div className="space-y-6">
              <SectionHeader title="Usage" description="Detailed resource utilization metrics." />
              <Card className="p-6 min-h-[300px] flex items-center justify-center bg-gray-50">
                <p className="text-gray-500">Customer Usage Graph Placeholder</p>
              </Card>
            </div>
          );
        }
    """),
    "app/customer/billing/page.tsx": textwrap.dedent("""\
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
    """),
    "app/customer/settings/page.tsx": textwrap.dedent("""\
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
    """),

    # Auth Pages
    "app/auth/login/page.tsx": textwrap.dedent("""\
        import React from 'react';
        import Card from "../../../components/ui/Card";
        import Input from "../../../components/ui/Input";
        import Button from "../../../components/ui/Button";
        import Link from 'next/link';
        import "../../globals.css";

        export default function LoginPage() {
          return (
            <div className="min-h-screen flex items-center justify-center bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
              <Card className="max-w-md w-full p-8 space-y-8">
                <div>
                  <h2 className="mt-2 text-center text-3xl font-extrabold text-gray-900">Sign in to NexlySol</h2>
                </div>
                <form className="mt-8 space-y-6" placeholder="Form submit disabled">
                  <div className="space-y-4">
                    <div>
                      <label htmlFor="email" className="block text-sm font-medium text-gray-700">Email address</label>
                      <Input id="email" name="email" type="email" required className="mt-1" />
                    </div>
                    <div>
                      <label htmlFor="password" className="block text-sm font-medium text-gray-700">Password</label>
                      <Input id="password" name="password" type="password" required className="mt-1" />
                    </div>
                  </div>
                  <div>
                    <Button className="w-full">Sign in</Button>
                  </div>
                </form>
                <div className="text-center text-sm">
                   Don't have an account? <Link href="/auth/signup" className="font-medium text-blue-600 hover:text-blue-500">Sign up</Link>
                </div>
              </Card>
            </div>
          );
        }
    """),
    "app/auth/signup/page.tsx": textwrap.dedent("""\
        import React from 'react';
        import Card from "../../../components/ui/Card";
        import Input from "../../../components/ui/Input";
        import Button from "../../../components/ui/Button";
        import Link from 'next/link';
        import "../../globals.css";

        export default function SignupPage() {
          return (
            <div className="min-h-screen flex items-center justify-center bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
              <Card className="max-w-md w-full p-8 space-y-8">
                <div>
                  <h2 className="mt-2 text-center text-3xl font-extrabold text-gray-900">Create an Account</h2>
                </div>
                <form className="mt-8 space-y-6" placeholder="Form submit disabled">
                  <div className="space-y-4">
                    <div>
                      <label htmlFor="name" className="block text-sm font-medium text-gray-700">Company Name</label>
                      <Input id="name" name="name" type="text" required className="mt-1" />
                    </div>
                    <div>
                      <label htmlFor="email" className="block text-sm font-medium text-gray-700">Email address</label>
                      <Input id="email" name="email" type="email" required className="mt-1" />
                    </div>
                    <div>
                      <label htmlFor="password" className="block text-sm font-medium text-gray-700">Password</label>
                      <Input id="password" name="password" type="password" required className="mt-1" />
                    </div>
                  </div>
                  <div>
                    <Button className="w-full">Sign up</Button>
                  </div>
                </form>
                <div className="text-center text-sm">
                   Already have an account? <Link href="/auth/login" className="font-medium text-blue-600 hover:text-blue-500">Log in</Link>
                </div>
              </Card>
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

print("saas page skeletons generated")
