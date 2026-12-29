import Link from "next/link";

export default function Page() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center bg-gray-50 p-8 text-center">
      <h1 className="text-4xl font-extrabold text-gray-900 mb-4">TicsLab</h1>
      <p className="text-gray-700 text-lg max-w-prose">
        Share files with your team and keep every version.
      </p>
      <div className="mt-8 space-x-4">
        <Link href="/login" className="inline-block bg-blue-600 text-white px-5 py-3 rounded-lg shadow hover:bg-blue-700 transition">
          Login
        </Link>
        <Link href="/register" className="inline-block bg-gray-600 text-white px-5 py-3 rounded-lg shadow hover:bg-gray-700 transition">
          Register
        </Link>
      </div>
    </main>
  );
}
