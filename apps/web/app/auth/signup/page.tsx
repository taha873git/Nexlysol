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
        <form className="mt-8 space-y-6">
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
            <p className="mt-2 text-center text-xs text-gray-500">Form submission disabled (scaffold).</p>
          </div>
        </form>
        <div className="text-center text-sm">
          Already have an account? <Link href="/auth/login" className="font-medium text-blue-600 hover:text-blue-500">Log in</Link>
        </div>
      </Card>
    </div>
  );
}
