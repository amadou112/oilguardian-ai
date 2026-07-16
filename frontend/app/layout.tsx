import type { Metadata } from "next";
import "./globals.css";
import "./modules.css";
import "./translator.css";
import { LanguageTranslator } from "../components/language-translator";

export const metadata: Metadata = {
  title: "OilGuardian AI | Command Center",
  description: "AI-powered oil and gas operations intelligence",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>{children}<LanguageTranslator/></body>
    </html>
  );
}
