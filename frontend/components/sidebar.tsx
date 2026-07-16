"use client";

import { Icon } from "./icons";
import Link from "next/link";
import { usePathname } from "next/navigation";

const primary = [
  ["grid", "Command center", "/"], ["activity", "Production", "/operations/production"], ["layers", "Assets", "/operations/assets"],
  ["wrench", "Maintenance", "/operations/maintenance"], ["shield", "Safety & incidents", "/operations/safety"], ["leaf", "Environment", "/operations/environment"],
  ["file", "Compliance", "/operations/compliance"], ["box", "Inventory", "/operations/inventory"],
];

export function Sidebar() {
  const pathname = usePathname();
  return <aside className="sidebar">
    <div className="brand"><div className="brand-mark"><span>O</span></div><div><strong>OILGUARDIAN</strong><small>OPERATIONS INTELLIGENCE</small></div></div>
    <nav aria-label="Primary navigation">
      <p className="nav-label">OPERATIONS</p>
      {primary.map(([icon, label, href], i) => <Link className={`nav-item ${pathname === href ? "active" : ""}`} href={href} key={label}><Icon name={icon}/><span>{label}</span>{i === 4 && <b>3</b>}</Link>)}
      <p className="nav-label second">INTELLIGENCE</p>
      <Link className={`nav-item ${pathname === "/guardian" ? "active" : ""}`} href="/guardian"><Icon name="spark"/><span>Ask Guardian AI</span><i>AI</i></Link>
      <Link className={`nav-item ${pathname === "/reports" ? "active" : ""}`} href="/reports"><Icon name="file"/><span>Reports</span></Link>
    </nav>
    <div className="system-card"><div><span className="pulse"/>SYSTEM STATUS</div><strong>All systems operational</strong><small>Updated 2 min ago</small></div>
    <div className="profile"><div className="avatar">AM</div><div><strong>Alex Morgan</strong><small>Operations Director</small></div><Icon name="chevron" size={16}/></div>
  </aside>;
}
