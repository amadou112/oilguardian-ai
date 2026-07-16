"use client";

import { useRef, type ElementType, type ComponentPropsWithoutRef, type PointerEvent } from "react";

type TiltCardProps<T extends ElementType> = {
  as?: T;
  maxTilt?: number;
  className?: string;
} & Omit<ComponentPropsWithoutRef<T>, "as" | "className">;

let reducedMotion: boolean | null = null;
function prefersReducedMotion() {
  if (reducedMotion === null) reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  return reducedMotion;
}

export function TiltCard<T extends ElementType = "div">({ as, maxTilt = 6, className = "", ...rest }: TiltCardProps<T>) {
  const Tag = (as ?? "div") as unknown as "div";
  const ref = useRef<HTMLElement>(null);

  function handleMove(e: PointerEvent) {
    if (e.pointerType !== "mouse" || prefersReducedMotion()) return;
    const el = ref.current;
    if (!el) return;
    const rect = el.getBoundingClientRect();
    const px = (e.clientX - rect.left) / rect.width;
    const py = (e.clientY - rect.top) / rect.height;
    el.style.setProperty("--rx", `${((0.5 - py) * maxTilt * 2).toFixed(2)}deg`);
    el.style.setProperty("--ry", `${((px - 0.5) * maxTilt * 2).toFixed(2)}deg`);
    el.style.setProperty("--mx", `${(px * 100).toFixed(1)}%`);
    el.style.setProperty("--my", `${(py * 100).toFixed(1)}%`);
  }

  function handleLeave() {
    const el = ref.current;
    if (!el) return;
    el.style.setProperty("--rx", "0deg");
    el.style.setProperty("--ry", "0deg");
  }

  return (
    <Tag
      ref={ref as never}
      className={`tilt ${className}`.trim()}
      onPointerMove={handleMove}
      onPointerLeave={handleLeave}
      {...rest}
    />
  );
}
