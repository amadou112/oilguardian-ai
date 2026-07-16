import Link from "next/link";
import { Icon } from "./icons";

export function AppHeader({ title }: { title?: string }) {
  return <header className="topbar"><Link className="mobile-brand" href="/">PM</Link><div className="search"><Icon name="search" size={18}/><span>{title ? `Search ${title.toLowerCase()}...` : "Search assets, reports, incidents..."}</span><kbd>⌘ K</kbd></div><div className="top-actions"><button className="icon-button" aria-label="Notifications"><Icon name="bell"/><b/></button><span className="divider"/><small>LIVE DATA</small><span className="live-dot"/></div></header>;
}
