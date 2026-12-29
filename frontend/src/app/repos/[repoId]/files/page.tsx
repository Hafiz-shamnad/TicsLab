"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { useRouter, useParams } from "next/navigation";
import { useAuth } from "@/app/context/AuthContext";
import API from "@/app/utils/api";

interface FileMeta {
  filename: string;
  uploaded_at: string;
}

export default function RepoFilesPage() {
  const { token, logout, loading: authLoading } = useAuth();
  const [files, setFiles] = useState<FileMeta[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const router = useRouter();
  const { repoId } = useParams() as { repoId: string };

  useEffect(() => {
    if (authLoading) return;
    if (!token) {
      router.push("/login");
      return;
    }
    API.get(`/api/repos/${repoId}/files`)
      .then((res) => setFiles(res.data))
      .catch((err) => {
        if (err.response?.status === 401) logout();
        else setError(err.response?.data?.detail || "Failed to fetch files.");
      })
      .finally(() => setLoading(false));
  }, [repoId, token, authLoading]);

  return (
    <section className="p-4 max-w-4xl mx-auto space-y-4">
      <Link href="/dashboard" className="text-blue-700 hover:underline">Back to repositories</Link>
      <h2 className="text-2xl font-semibold">Files</h2>
      {loading && <p>Loading files...</p>}
      {error && <p className="text-red-600">{error}</p>}
      {!loading && !error && files.length === 0 && <p className="text-gray-600">No files yet.</p>}
      <ul className="space-y-2">
        {files.map((file) => (
          <li key={file.filename} className="bg-gray-100 px-4 py-2 rounded">
            <Link href={`/repos/${repoId}/files/${encodeURIComponent(file.filename)}/versions`} className="hover:underline">
              {file.filename}
            </Link>{" "}
            <span className="text-sm text-gray-500">uploaded {new Date(file.uploaded_at + "Z").toLocaleString()}</span>
          </li>
        ))}
      </ul>
    </section>
  );
}
