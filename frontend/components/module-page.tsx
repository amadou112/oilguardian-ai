import Link from "next/link";
import { AppHeader } from "./app-header";
import { Icon } from "./icons";
import { Sidebar } from "./sidebar";
import { TiltCard } from "./tilt-card";
import { AnimatedValue } from "./animated-value";

export type ModuleConfig = {
  title: string; eyebrow: string; description: string; action: string; icon: string;
  metrics: { label: string; value: string; detail: string; tone?: string }[];
  columns: string[]; rows: string[][];
  insight: string; chart: number[];
};

export function ModulePage({ config }: { config: ModuleConfig }) {
  const max = Math.max(...config.chart);
  return <div className="app-shell"><Sidebar/><main><AppHeader title={config.title}/><div className="content module-content">
    <div className="crumb"><Link href="/">Command center</Link><span>/</span>{config.title}</div>
    <section className="module-head"><div className={`module-symbol ${config.icon}`}><Icon name={config.icon}/></div><div><p>{config.eyebrow}</p><h1>{config.title}</h1><span>{config.description}</span></div><button className="primary">＋ {config.action}</button></section>
    <section className="module-metrics">{config.metrics.map((m,i)=><TiltCard as="article" style={{"--i":i} as React.CSSProperties} key={m.label}><p>{m.label}</p><strong className={m.tone || ""}><AnimatedValue value={m.value}/></strong><span>{m.detail}</span></TiltCard>)}</section>
    <section className="module-grid"><article className="panel trend-panel"><div className="panel-head"><div><h2>{config.title} trend</h2><p>Rolling operational view · Synthetic demo data</p></div><button className="plain">Last 30 days⌄</button></div><div className="bar-chart">{config.chart.map((v,i)=><div className="bar-column" style={{"--i":i} as React.CSSProperties} key={i}><div className="bar" style={{height:`${Math.max(8,v/max*100)}%`}}/><span>{i%3===0 ? `${i+1}` : ""}</span></div>)}</div></article>
    <article className="panel module-insight"><div className="insight-orb"><Icon name="spark" size={25}/></div><span>PETROMIND AI INSIGHT</span><h2>Operational recommendation</h2><p>{config.insight}</p><button>Review evidence <Icon name="arrow" size={15}/></button><small>AI-generated · Requires human review</small></article></section>
    <section className="panel data-panel"><div className="panel-head"><div><h2>Operational register</h2><p>Current records and priority items</p></div><div className="table-actions"><button>Filter</button><button>Export</button></div></div><div className="table-scroll"><table><thead><tr>{config.columns.map(c=><th key={c}>{c}</th>)}<th/></tr></thead><tbody>{config.rows.map((row,i)=><tr style={{"--i":i} as React.CSSProperties} key={i}>{row.map((cell,j)=><td key={j}>{j === row.length-1 ? <span className={`status-tag ${cell.toLowerCase().replaceAll(" ","-")}`}>{cell}</span> : cell}</td>)}<td><button aria-label="Open record"><Icon name="chevron" size={16}/></button></td></tr>)}</tbody></table></div></section>
  </div></main></div>;
}
