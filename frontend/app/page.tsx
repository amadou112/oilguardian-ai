import { ProductionChart, HealthDonut } from "../components/charts";
import { Icon } from "../components/icons";
import { Sidebar } from "../components/sidebar";
import { TiltCard } from "../components/tilt-card";
import { AnimatedValue } from "../components/animated-value";

const metrics = [
  { label: "TODAY'S PRODUCTION", value: "72,480", unit: "BOE", delta: "+2.4%", note: "vs. yesterday", icon: "activity", tone: "gold" },
  { label: "FACILITY AVAILABILITY", value: "96.8", unit: "%", delta: "+0.6%", note: "vs. last week", icon: "layers", tone: "green" },
  { label: "OPEN INCIDENTS", value: "3", unit: "", delta: "1 high priority", note: "Requires attention", icon: "alert", tone: "red" },
  { label: "MAINTENANCE BACKLOG", value: "28", unit: "orders", delta: "−4", note: "vs. last week", icon: "wrench", tone: "blue" },
];

const risks = [
  { score: 92, name: "Compressor C-204", place: "North Ridge Processing", issue: "Vibration anomaly detected", age: "14 min ago", level: "CRITICAL" },
  { score: 78, name: "Pipeline Segment PL-17B", place: "Eastern Transmission", issue: "Corrosion risk increasing", age: "2 hours ago", level: "HIGH" },
  { score: 71, name: "Pump P-118", place: "Westfield Station", issue: "Efficiency below threshold", age: "4 hours ago", level: "HIGH" },
];

export default function Dashboard() {
  return <div className="app-shell"><Sidebar/><main>
    <header className="topbar"><div className="mobile-brand">PM</div><div className="search"><Icon name="search" size={18}/><span>Search assets, reports, incidents...</span><kbd>⌘ K</kbd></div><div className="top-actions"><button className="icon-button" aria-label="Notifications"><Icon name="bell"/><b/></button><span className="divider"/><small>LIVE DATA</small><span className="live-dot"/></div></header>
    <div className="content">
      <section className="page-head"><div><p>WEDNESDAY, JULY 15</p><h1>Good morning, Alex.</h1><span>Here&apos;s what&apos;s happening across your operations.</span></div><div className="head-actions"><button className="secondary"><Icon name="file" size={17}/> Export report</button><button className="primary"><Icon name="spark" size={17}/> Ask PetroMind AI</button></div></section>
      <section className="metric-grid">{metrics.map((m,i) => <TiltCard as="article" className="metric-card" style={{"--i":i} as React.CSSProperties} key={m.label}><div className={`metric-icon ${m.tone}`}><Icon name={m.icon}/></div><p>{m.label}</p><div><strong><AnimatedValue value={m.value}/></strong><span>{m.unit}</span></div><footer className={m.tone === "red" ? "warning" : ""}><b>{m.delta}</b> {m.note}</footer></TiltCard>)}</section>
      <section className="main-grid">
        <article className="panel production"><div className="panel-head"><div><h2>Production performance</h2><p>Actual vs. target · Last 7 days</p></div><div className="legend"><span><i className="actual"/>Actual</span><span><i className="target"/>Target</span><button>7 days⌄</button></div></div><ProductionChart/><div className="production-footer"><div><span>7-DAY AVERAGE</span><strong>69,240 <small>BOE/day</small></strong></div><div><span>VS. TARGET</span><strong className="positive">+1.8%</strong></div><div><span>EST. MONTH-END</span><strong>2.14M <small>BOE</small></strong></div></div></article>
        <article className="panel health"><div className="panel-head"><div><h2>Asset health</h2><p>500 monitored assets</p></div><button className="plain">View all <Icon name="arrow" size={15}/></button></div><HealthDonut/><div className="ai-note"><Icon name="spark" size={17}/><p><strong>AI INSIGHT</strong><span>Asset health improved 2.1% this month. 6 assets need attention.</span></p><Icon name="chevron" size={16}/></div></article>
      </section>
      <section className="bottom-grid">
        <article className="panel risks"><div className="panel-head"><div><h2>Priority risks</h2><p>AI-ranked by operational impact</p></div><button className="plain">View risk register <Icon name="arrow" size={15}/></button></div><div className="risk-list">{risks.map((r,i) => <div className="risk-row" style={{"--i":i} as React.CSSProperties} key={r.name}><div className={`risk-score ${r.level.toLowerCase()}`}><strong><AnimatedValue value={String(r.score)}/></strong><span>RISK</span></div><div className="risk-main"><div><h3>{r.name}</h3><span className={`pill ${r.level.toLowerCase()}`}>{r.level}</span></div><p>{r.place}</p><footer><Icon name="alert" size={14}/>{r.issue}<time>{r.age}</time></footer></div><button aria-label={`Open ${r.name}`}><Icon name="chevron" size={18}/></button></div>)}</div></article>
        <article className="panel brief"><div className="brief-head"><div className="guardian"><Icon name="spark"/></div><div><span>PETROMIND AI</span><h2>Executive briefing</h2></div><small>Generated 8:42 AM</small></div><p>Production is tracking <strong>1.8% above target</strong>, supported by improved uptime at North Ridge. One critical compressor anomaly requires review within 24 hours.</p><div className="brief-stats"><div><i className="green-check">✓</i><span><strong>Positive momentum</strong>Availability at 96.8%</span></div><div><i className="red-flag">!</i><span><strong>Attention required</strong>3 priority risks identified</span></div></div><button className="brief-button">View full briefing <Icon name="arrow" size={16}/></button><small className="disclaimer">AI-generated · Requires human review</small></article>
      </section>
    </div>
  </main></div>;
}
