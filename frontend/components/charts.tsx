import { AnimatedValue } from "./animated-value";

export function ProductionChart() {
  return <div className="chart-wrap">
    <div className="y-axis"><span>80K</span><span>60K</span><span>40K</span><span>20K</span><span>0</span></div>
    <svg className="line-chart" viewBox="0 0 700 210" preserveAspectRatio="none" role="img" aria-label="Production actual and target for the last seven days">
      <defs><linearGradient id="area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#d9a72e" stopOpacity=".25"/><stop offset="1" stopColor="#d9a72e" stopOpacity="0"/></linearGradient></defs>
      {[20,65,110,155,200].map(y => <line key={y} x1="0" x2="700" y1={y} y2={y} stroke="#e7e8e5" strokeDasharray="3 4"/>)}
      <path d="M0 103 C45 96 70 82 115 91 S180 110 230 86 S310 75 350 68 S430 90 470 83 S545 60 585 64 S650 69 700 52 L700 210 L0 210Z" fill="url(#area)"/>
      <path d="M0 82 C100 79 130 76 230 74 S350 69 470 66 S600 62 700 58" fill="none" stroke="#9ba19c" strokeWidth="2" strokeDasharray="8 7"/>
      <path className="draw-path" d="M0 103 C45 96 70 82 115 91 S180 110 230 86 S310 75 350 68 S430 90 470 83 S545 60 585 64 S650 69 700 52" fill="none" stroke="#c89418" strokeWidth="3"/>
      {[0,115,230,350,470,585,700].map((x,i)=><circle className="pop-dot" style={{"--i":i} as React.CSSProperties} key={x} cx={x} cy={[103,91,86,68,83,64,52][i]} r="4" fill="#fff" stroke="#c89418" strokeWidth="3"/>)}
    </svg>
    <div className="x-axis"><span>Jul 9</span><span>Jul 10</span><span>Jul 11</span><span>Jul 12</span><span>Jul 13</span><span>Jul 14</span><span>Today</span></div>
  </div>;
}

export function HealthDonut() {
  return <div className="health-layout"><div className="donut"><div><strong><AnimatedValue value="87%"/></strong><span>Healthy</span></div></div><div className="health-legend">
    <p><i className="dot healthy"/><span>Healthy</span><strong><AnimatedValue value="436"/></strong></p><p><i className="dot monitor"/><span>Monitor</span><strong><AnimatedValue value="49"/></strong></p><p><i className="dot critical"/><span>Critical</span><strong><AnimatedValue value="15"/></strong></p>
  </div></div>;
}
