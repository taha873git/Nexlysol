export default function Home() {
  return (
    <main className="p-24">
      <h1 className="text-4xl font-bold">NexlySol Web Placeholder</h1>
      <ul className="mt-8 space-y-4">
        <li><a href="/admin" className="text-blue-500 hover:underline">Admin Panel</a></li>
        <li><a href="/customer" className="text-blue-500 hover:underline">Customer Panel</a></li>
      </ul>
    </main>
  );
}
