
import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "AI 平行时间线模拟器",
  description: "用 AI 模拟你的未来",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="zh-CN">
      <body>{children}</body>
    </html>
  );
}
