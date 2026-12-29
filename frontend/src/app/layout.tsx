import type { Metadata } from 'next';
import './styles/globals.css';
import { AuthProvider } from "./context/AuthContext";

export const metadata: Metadata = {
  title: 'TicsLab',
  description: 'Share files with your team and keep every version.',
};


export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <AuthProvider>
          {children}
        </AuthProvider>
      </body>
    </html>
  );
}