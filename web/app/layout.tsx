import type { Metadata } from "next";
import { Schibsted_Grotesk, Zilla_Slab } from "next/font/google";
import "./globals.css";

// Two voices: the brief looks printed, the controls around it don't
const print = Zilla_Slab({ subsets: ["latin"], weight: ["400", "600"], variable: "--print" });
const tool = Schibsted_Grotesk({ subsets: ["latin"], variable: "--tool" });

export const metadata: Metadata = {
  title: "Company Researcher",
  description: "Facts about any company, with a source for each one.",
};

export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={`${print.variable} ${tool.variable}`}>
      <body>{children}</body>
    </html>
  );
}
