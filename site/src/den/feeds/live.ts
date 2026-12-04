import { useEffect, useState } from "react";
import { BUNDLED } from "./bundled";
import type { Feed } from "./types";

// The crews write new sessions to the public GitHub repo several times a day.
// The site shows the bundled copy straight away, then swaps in the latest one.
const RAW = "https://raw.githubusercontent.com/CyberGlyph-T2/gamble-den/refs/heads/claude/project-thread-sg57s8/crew/feeds";

export function useFeed(room: string): Feed | undefined {
  const [feed, setFeed] = useState<Feed | undefined>(BUNDLED[room]);
  useEffect(() => {
    setFeed(BUNDLED[room]);
    if (!BUNDLED[room]) return;
    let alive = true;
    fetch(`${RAW}/${room}.json?t=${Math.floor(Date.now() / 300000)}`)
      .then((r) => (r.ok ? r.json() : null))
      .then((f: Feed | null) => {
        if (alive && f && Array.isArray(f.chatter) && f.session >= (BUNDLED[room]?.session ?? 0)) setFeed(f);
      })
      .catch(() => {});
    return () => {
      alive = false;
    };
  }, [room]);
  return feed;
}
