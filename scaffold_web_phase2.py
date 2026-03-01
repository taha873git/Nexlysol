import os
import textwrap

base_dir = "c:/Users/LENOVO/Desktop/nexlysol/apps/web"

directories = [
    "components/layout",
    "components/ui",
]

files = {
    "package.json": textwrap.dedent("""\
        {
          "name": "web",
          "version": "1.0.0",
          "private": true,
          "scripts": {
            "dev": "next dev",
            "build": "next build",
            "start": "next start"
          },
          "dependencies": {
            "react": "^18",
            "react-dom": "^18",
            "next": "14.2.3"
          },
          "devDependencies": {
            "typescript": "^5",
            "@types/node": "^20",
            "@types/react": "^18",
            "@types/react-dom": "^18",
            "postcss": "^8",
            "tailwindcss": "^3.4.1"
          }
        }
    """),
    "components/layout/AdminLayout.tsx": textwrap.dedent("""\
        import React from 'react';

        export default function AdminLayout({ children }: { children: React.ReactNode }) {
          return (
            <div className="min-h-screen bg-gray-100 flex flex-col">
              <header className="bg-white shadow p-4 font-semibold text-lg">Admin Header</header>
              <div className="flex flex-1">
                <aside className="w-64 bg-gray-800 text-white p-4">Admin Sidebar</aside>
                <main className="flex-1 p-6">{children}</main>
              </div>
            </div>
          );
        }
    """),
    "components/layout/CustomerLayout.tsx": textwrap.dedent("""\
        import React from 'react';

        export default function CustomerLayout({ children }: { children: React.ReactNode }) {
          return (
            <div className="min-h-screen bg-white flex flex-col">
              <header className="bg-blue-600 text-white p-4 font-semibold text-lg">Customer Header</header>
              <main className="flex-1 p-6">{children}</main>
              <footer className="bg-gray-100 p-4 text-center text-sm text-gray-500">Customer Footer</footer>
            </div>
          );
        }
    """),
    "components/ui/PlaceholderCard.tsx": textwrap.dedent("""\
        import React from 'react';

        export default function PlaceholderCard({ title, description }: { title: string; description: string }) {
          return (
            <div className="border rounded-lg shadow-sm p-6 bg-white overflow-hidden">
              <h3 className="text-xl font-semibold mb-2">{title}</h3>
              <p className="text-gray-600">{description}</p>
            </div>
          );
        }
    """),
    "app/layout.tsx": textwrap.dedent("""\
        import "./globals.css";
        import type { Metadata } from "next";

        export const metadata: Metadata = {
          title: "NexlySol Web",
          description: "NexlySol Web Monorepo",
        };

        export default function RootLayout({
          children,
        }: {
          children: React.ReactNode;
        }) {
          return (
            <html lang="en">
              <body className="antialiased text-gray-900 bg-gray-50">{children}</body>
            </html>
          );
        }
    """),
    "app/admin/layout.tsx": textwrap.dedent("""\
        import AdminLayout from "../../components/layout/AdminLayout";

        export default function Layout({ children }: { children: React.ReactNode }) {
          return <AdminLayout>{children}</AdminLayout>;
        }
    """),
    "app/admin/page.tsx": textwrap.dedent("""\
        import PlaceholderCard from "../../components/ui/PlaceholderCard";

        export default function AdminPage() {
          return (
            <div className="flex flex-col gap-4">
              <h1 className="text-3xl font-bold">Admin Dashboard</h1>
              <PlaceholderCard title="Overview" description="Admin dashboard overview placeholder." />
            </div>
          );
        }
    """),
    "app/customer/layout.tsx": textwrap.dedent("""\
        import CustomerLayout from "../../components/layout/CustomerLayout";

        export default function Layout({ children }: { children: React.ReactNode }) {
          return <CustomerLayout>{children}</CustomerLayout>;
        }
    """),
    "app/customer/page.tsx": textwrap.dedent("""\
        import PlaceholderCard from "../../components/ui/PlaceholderCard";

        export default function CustomerPage() {
          return (
            <div className="flex flex-col gap-4">
              <h1 className="text-3xl font-bold">Customer Portal</h1>
              <PlaceholderCard title="Welcome" description="Customer portal welcome placeholder." />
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

print("Web platform hardened successfully.")
