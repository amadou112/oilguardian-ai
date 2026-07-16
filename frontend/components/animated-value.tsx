"use client";

import { useEffect, useRef, useState } from "react";

type Parsed = { prefix: string; suffix: string; decimals: number; grouped: boolean; target: number };

function parse(raw: string): Parsed | null {
  const match = raw.match(/^([^\d]*)([\d,]+(?:\.\d+)?)([\s\S]*)$/);
  if (!match) return null;
  const [, prefix, number, suffix] = match;
  const decimals = number.includes(".") ? number.split(".")[1].length : 0;
  const grouped = number.includes(",");
  const target = parseFloat(number.replace(/,/g, ""));
  if (Number.isNaN(target)) return null;
  return { prefix, suffix, decimals, grouped, target };
}

function format(n: number, decimals: number, grouped: boolean) {
  const fixed = n.toFixed(decimals);
  if (!grouped) return fixed;
  const [whole, frac] = fixed.split(".");
  const withCommas = whole.replace(/\B(?=(\d{3})+(?!\d))/g, ",");
  return frac ? `${withCommas}.${frac}` : withCommas;
}

export function AnimatedValue({ value, duration = 900 }: { value: string; duration?: number }) {
  const parsed = useRef(parse(value)).current;
  const [display, setDisplay] = useState(() => (parsed ? format(0, parsed.decimals, parsed.grouped) : value));
  const started = useRef(false);

  useEffect(() => {
    if (!parsed || started.current) return;
    started.current = true;
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      setDisplay(format(parsed.target, parsed.decimals, parsed.grouped));
      return;
    }
    const start = performance.now();
    let frame: number;
    function tick(now: number) {
      const t = Math.min(1, (now - start) / duration);
      const eased = 1 - Math.pow(1 - t, 3);
      setDisplay(format(parsed!.target * eased, parsed!.decimals, parsed!.grouped));
      if (t < 1) frame = requestAnimationFrame(tick);
    }
    frame = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(frame);
  }, [parsed, duration]);

  if (!parsed) return <>{value}</>;
  return (
    <>
      {parsed.prefix}
      {display}
      {parsed.suffix}
    </>
  );
}
