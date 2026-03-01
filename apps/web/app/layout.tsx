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
