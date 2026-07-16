import { notFound } from "next/navigation";
import { ModulePage } from "../../../components/module-page";
import { modules } from "../../../lib/modules";

export function generateStaticParams() { return Object.keys(modules).map(module => ({ module })); }

export default async function OperationsModule({ params }: { params: Promise<{ module: string }> }) {
  const { module } = await params;
  const config = modules[module];
  if (!config) notFound();
  return <ModulePage config={config}/>;
}
