import { Link, createFileRoute } from "@tanstack/react-router";
import { useEffect, useState, type CSSProperties } from "react";
import denCss from "../den/den.css?url";
import { POSES, ROOMS, type Kind, type Room, type Staff } from "../den/rooms";
import { useFeed } from "../den/feeds/live";
import type { Feed } from "../den/feeds/types";

type Search = { room?: string };

export const Route = createFileRoute("/")({
  validateSearch: (s: Record<string, unknown>): Search => ({
    room: typeof s.room === "string" && ROOMS.some((r) => r.id === s.room) ? s.room : undefined,
  }),
  head: () => ({
    links: [
      { rel: "preconnect", href: "https://fonts.googleapis.com" },
      { rel: "preconnect", href: "https://fonts.gstatic.com", crossOrigin: "anonymous" },
      {
        rel: "stylesheet",
        href: "https://fonts.googleapis.com/css2?family=Pixelify+Sans:wght@400;600;700&family=VT323&display=swap",
      },
      { rel: "stylesheet", href: denCss },
    ],
  }),
  component: Building,
});

const cssVars = (o: Record<string, string>) => o as CSSProperties;

const KIND_LABEL: Record<Kind, string> = {
  work: "Workstation",
  play: "Game corner",
  lounge: "Lounge",
  decor: "Decor",
};

function useClock() {
  const [now, setNow] = useState<string>("--:--");
  useEffect(() => {
    const tick = () =>
      setNow(new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }));
    tick();
    const id = setInterval(tick, 15000);
    return () => clearInterval(id);
  }, []);
  return now;
}

function Building() {
  const { room: roomId } = Route.useSearch();
  const room = ROOMS.find((r) => r.id === roomId) ?? ROOMS[0];
  const clock = useClock();
  const built = ROOMS.filter((r) => r.image).length;
  const desks = ROOMS.reduce((n, r) => n + (r.team ? r.team.director + r.team.analysts : 0), 0);
  const hired = ROOMS.reduce((n, r) => n + (r.staff?.length ?? 0), 0);

  return (
    <div className="den" style={cssVars({ "--room": room.accent })}>
      <header className="den-top">
        <div className="den-brand">
          <span className="den-mark" aria-hidden>
            D
          </span>
          <div>
            <div className="den-name">The Den</div>
            <div className="den-sub">Sports research building · props and parlays</div>
          </div>
        </div>
        <div className="den-status">
          <span className="den-pill den-pill--live">
            <i /> Lights on
          </span>
          <span className="den-pill">
            {built} / {ROOMS.length} rooms built
          </span>
          <span className="den-pill">{hired} / {desks} staff designed</span>
          <span className="den-pill den-mono">{clock}</span>
        </div>
      </header>

      <nav className="den-floors" aria-label="Rooms">
        {ROOMS.map((r) => (
          <Link
            key={r.id}
            to="/"
            search={{ room: r.id === "lobby" ? undefined : r.id }}
            className={`den-floor${r.id === room.id ? " is-active" : ""}${r.image ? "" : " is-wip"}`}
            style={cssVars({ "--c": r.accent })}
          >
            <span className="den-floor-dot" />
            {r.name}
            {!r.image && <span className="den-floor-wip">soon</span>}
          </Link>
        ))}
      </nav>

      <RoomView key={room.id} room={room} />

      <footer className="den-ticker" aria-label="Status ticker">
        <div className="den-ticker-track">
          {Array.from({ length: 2 }).map((_, i) => (
            <div className="den-ticker-run" key={i} aria-hidden={i === 1}>
              <span>BUILDING OPEN</span>
              <span>{built} ROOMS READY</span>
              <span>{ROOMS.length - built} UNDER CONSTRUCTION</span>
              <span>DIRECTORS · NOT HIRED</span>
              <span>ANALYSTS · NOT HIRED</span>
              <span>BOARDROOM · HEAD CHAIR RESERVED</span>
              <span>BREAK ROOM · COFFEE ON</span>
            </div>
          ))}
        </div>
      </footer>
    </div>
  );
}

function RoomView({ room }: { room: Room }) {
  const [active, setActive] = useState<string>(room.stations[0]?.id ?? "");
  const [showSeats, setShowSeats] = useState(false);
  const [showTeam, setShowTeam] = useState(true);
  const station = room.stations.find((s) => s.id === active) ?? room.stations[0];
  const seatsHere = room.seats.filter((s) => s.station === station?.id);

  return (
    <main className="den-main">
      <section className="den-stage-wrap" aria-label={room.name}>
        <div className="den-stage">
          {room.image ? (
            <>
              <img
                className="den-bg"
                src={room.image}
                alt={`${room.name}: ${room.tagline}`}
                width={1344}
                height={752}
              />
              <div className="den-fx den-fx--screens" aria-hidden />
              <div className="den-fx den-fx--vignette" aria-hidden />
              {room.stations.map((s) => (
                <button
                  key={s.id}
                  type="button"
                  className={`den-hot den-hot--${s.kind}${active === s.id ? " is-active" : ""}`}
                  style={{
                    left: `${s.box[0]}%`,
                    top: `${s.box[1]}%`,
                    width: `${s.box[2]}%`,
                    height: `${s.box[3]}%`,
                  }}
                  onClick={() => setActive(s.id)}
                  aria-pressed={active === s.id}
                  aria-label={s.name}
                >
                  <span className="den-hot-tag">{s.name}</span>
                </button>
              ))}
              {/* Agent layer: phase 2 drops animated staff here, keyed by seat id and role. */}
              <div className="den-agents" data-layer="agents" data-room={room.id}>
                {room.seats.map((seat) => (
                  <div
                    key={seat.id}
                    className={`den-seat den-seat--${seat.role}${showSeats ? " is-visible" : ""}${
                      seat.station === station?.id ? " is-here" : ""
                    }`}
                    data-seat={seat.id}
                    data-role={seat.role}
                    style={{ left: `${seat.x}%`, top: `${seat.y}%` }}
                    title={seat.label}
                  />
                ))}
              </div>
              {room.staff && showTeam && (
                <div className="den-staff-layer" aria-label="Team preview">
                  {room.staff.map((p) => {
                    const seat = room.seats.find((s) => s.id === p.seat);
                    if (!seat) return null;
                    return (
                      <Sprite
                        key={p.id}
                        person={p}
                        className={`den-sprite den-sprite--${p.pose}${p.behindCounter ? " den-sprite--behind" : ""}`}
                        style={{ left: `${seat.x}%`, top: `${seat.y}%` }}
                      />
                    );
                  })}
                </div>
              )}
            </>
          ) : (
            <div className="den-wip">
              <div className="den-wip-tape" aria-hidden />
              <div className="den-wip-body">
                <div className="den-wip-kicker">Under construction</div>
                <div className="den-wip-title">{room.name}</div>
                <p className="den-wip-copy">{room.tagline}</p>
                <div className="den-wip-plan">
                  <span>1 director desk</span>
                  <span>4 analyst desks</span>
                  <span>Big Board</span>
                </div>
              </div>
              <div className="den-wip-tape den-wip-tape--bottom" aria-hidden />
            </div>
          )}

          {room.flair && (
            <div
              className="den-pennant"
              style={cssVars({ "--f1": room.flair.colors[0], "--f2": room.flair.colors[1], "--f3": room.flair.colors[2] })}
            >
              <span className="den-pennant-emblem" aria-hidden>
                {room.flair.emblem}
              </span>
              <span className="den-pennant-title">{room.flair.title}</span>
            </div>
          )}
        </div>
      </section>

      <aside className="den-panel">
        <div className="den-room-card">
          <div className="den-card-kind">{room.floor}</div>
          <h1 className="den-room-title">{room.name}</h1>
          <p className="den-card-copy">{room.tagline}</p>
          {room.flair && <div className="den-room-flair">{room.flair.sub}</div>}
          {room.team && !room.staff && (
            <div className="den-roster">
              <div className="den-roster-row">
                <span>Director</span>
                <b className="den-dim">Vacant</b>
              </div>
              <div className="den-roster-row">
                <span>Analysts</span>
                <b className="den-mono">0 / {room.team.analysts}</b>
              </div>
            </div>
          )}
          {room.staff && (
            <div className="den-team">
              <div className="den-team-head">
                <span>The team · preview</span>
                {room.sheet && (
                  <a href={room.sheet} target="_blank" rel="noreferrer">
                    Character sheet
                  </a>
                )}
              </div>
              {room.staff.map((p) => (
                <div className="den-team-row" key={p.id}>
                  <Sprite person={p} pose="front" className="den-sprite-thumb" />
                  <div>
                    <div className="den-team-name">
                      {p.name} <span>{p.title}</span>
                    </div>
                    <p className="den-team-bio">{p.bio}</p>
                  </div>
                </div>
              ))}
              <label className="den-toggle">
                <input
                  type="checkbox"
                  checked={showTeam}
                  onChange={(e) => setShowTeam(e.target.checked)}
                />
                <span className="den-toggle-track" />
                Show team in the room
              </label>
            </div>
          )}
        </div>

        {room.id === "boardroom" ? (
          <>
            <LiveFeed room="nfl" cardOnly />
            <LiveFeed room="nba" cardOnly />
          </>
        ) : (
          <LiveFeed room={room.id} />
        )}

        {room.image && station && (
          <>
            <div className="den-card">
              <div className="den-card-kind">{KIND_LABEL[station.kind]}</div>
              <h2 className="den-card-title">{station.name}</h2>
              <p className="den-card-copy">{station.blurb}</p>
              <div className="den-card-row">
                <span>Spots here</span>
                <b className="den-mono">{seatsHere.length || "n/a"}</b>
              </div>
            </div>

            <nav className="den-dir" aria-label="In this room">
              <div className="den-dir-head">In this room</div>
              {room.stations.map((s) => (
                <button
                  key={s.id}
                  type="button"
                  className={`den-dir-item${active === s.id ? " is-active" : ""}`}
                  onClick={() => setActive(s.id)}
                >
                  <span className={`den-dot den-dot--${s.kind}`} />
                  {s.name}
                </button>
              ))}
            </nav>

            <label className="den-toggle">
              <input
                type="checkbox"
                checked={showSeats}
                onChange={(e) => setShowSeats(e.target.checked)}
              />
              <span className="den-toggle-track" />
              Show staff spots
            </label>
          </>
        )}
      </aside>
    </main>
  );
}

function Sprite({
  person,
  pose,
  className,
  style,
}: {
  person: Staff;
  pose?: Staff["pose"];
  className: string;
  style?: CSSProperties;
}) {
  const frame = POSES.indexOf(pose ?? person.pose);
  return (
    <div
      className={className}
      title={`${person.name}, ${person.title}`}
      style={{
        ...style,
        backgroundImage: `url(${person.sprite})`,
        backgroundPosition: `${(frame / (POSES.length - 1)) * 100}% 0`,
      }}
    />
  );
}

function LiveFeed({ room, cardOnly }: { room: string; cardOnly?: boolean }) {
  const feed = useFeed(room);
  return feed ? <RoomFeed feed={feed} cardOnly={cardOnly} /> : null;
}

// Live feel: a session's chatter appears line by line over time instead of all at once.
function useDrip(feed: Feed) {
  const calc = () => {
    if (!feed.postedAt || !feed.dripMinutes) return feed.chatter.length;
    const mins = (Date.now() - Date.parse(feed.postedAt)) / 60000;
    return Math.min(feed.chatter.length, 3 + Math.max(0, Math.floor(mins / feed.dripMinutes)));
  };
  const [shown, setShown] = useState(feed.chatter.length);
  useEffect(() => {
    setShown(calc());
    const id = setInterval(() => setShown(calc()), 15000);
    return () => clearInterval(id);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [feed]);
  return shown;
}

const STATUS_LABEL = { approved: "Approved", hold: "On hold", rejected: "Sent back" } as const;

function RoomFeed({ feed, cardOnly }: { feed: Feed; cardOnly?: boolean }) {
  const who = (id: string) => feed.speakers.find((p) => p.id === id);
  const [tab, setTab] = useState<"chat" | "card" | "comp">(cardOnly ? "card" : "chat");
  const tabs: Array<"chat" | "card" | "comp"> = cardOnly
    ? ["card"]
    : (["chat", "card", "comp"] as const).filter((t) => t === "chat" || (t === "card" ? feed.card.length : feed.comp.length) > 0);
  const shown = useDrip(feed);
  const roomLabel =
    feed.room === "breakroom" ? "Break room log" : feed.room === "lobby" ? "Kiko's pink notebook" : "Room feed";
  return (
    <section className="den-feed" aria-label="Room feed">
      <div className="den-feed-head">
        <span className="den-feed-live">
          <i /> {cardOnly ? `On the big screen · ${feed.room.toUpperCase()} room` : roomLabel}
        </span>
        <span className="den-mono">{feed.when}</span>
      </div>
      <div className="den-feed-title">{feed.title}</div>
      <p className="den-feed-copy">{feed.headline}</p>
      {tabs.length > 1 && (
        <div className="den-feed-tabs" role="tablist">
          {tabs.map((t) => (
            <button
              key={t}
              type="button"
              role="tab"
              aria-selected={tab === t}
              className={tab === t ? "is-active" : ""}
              onClick={() => setTab(t)}
            >
              {t === "chat" ? "Chatter" : t === "card" ? "Pick card" : "Tipping comp"}
            </button>
          ))}
        </div>
      )}

      {tab === "chat" && (
        <>
          <div className="den-feed-watch">
            <div className="den-feed-sub">{feed.room === "breakroom" ? "Who stepped out" : feed.room === "lobby" ? "Sticky notes for Cap" : "Watch party"}</div>
            {feed.watch.map((w) => (
              <div key={w.game} className="den-feed-watch-row">
                <b>{w.game}</b>
                <span>{w.lesson}</span>
              </div>
            ))}
          </div>
          <div className="den-feed-chat">
            {feed.chatter.slice(0, shown).map((l, i) => {
              const p = who(l.who);
              return (
                <div key={i} className="den-feed-line" style={cssVars({ "--who": p?.color ?? "#ccc" })}>
                  <span className="den-feed-who">{p?.name ?? l.who}</span>
                  <span>{l.text}</span>
                </div>
              );
            })}
            {shown < feed.chatter.length && (
              <div className="den-feed-typing">
                {who(feed.chatter[shown].who)?.name ?? "Someone"} is typing<span>...</span>
              </div>
            )}
          </div>
        </>
      )}

      {tab === "card" && (
        <>
          <div className="den-feed-card">
            {feed.card.map((c) => (
              <div key={c.pick} className={`den-feed-pick is-${c.status}`}>
                <div className="den-feed-pick-top">
                  <b>{c.pick}</b>
                  <span className="den-feed-badge">{STATUS_LABEL[c.status]}</span>
                </div>
                <div className="den-feed-pick-meta">
                  {[c.line, c.stake, c.by && `by ${c.by}`].filter(Boolean).join(" · ")}
                </div>
                <div className="den-feed-pick-why">{c.why}</div>
              </div>
            ))}
          </div>
          <blockquote className="den-feed-quote" style={cssVars({ "--who": feed.speakers[0]?.color ?? "#d3bc8d" })}>
            <b>{feed.speakers[0]?.name} to Cap:</b> {feed.directorNote}
          </blockquote>
          {feed.bossNote && (
            <blockquote className="den-feed-quote" style={cssVars({ "--who": who("tash")?.color ?? "#ff7ab6" })}>
              <b>Tash:</b> {feed.bossNote}
            </blockquote>
          )}
          <div className="den-feed-fine">
            Record: {feed.record}. Research, not guarantees. Paper units: 1u = 1% of money you can afford to lose. Never chase.
            Gambling Help Online 1800 858 858.
          </div>
        </>
      )}

      {tab === "comp" && (
        <div className="den-feed-comp">
          {[...feed.comp]
            .sort((a, b) => b.points - a.points)
            .map((c, i) => {
              const p = who(c.id);
              return (
                <div key={c.id} className="den-feed-comp-row" style={cssVars({ "--who": p?.color ?? "#ccc" })}>
                  <span className="den-mono">{i + 1}</span>
                  <b>{p?.name}</b>
                  <span className="den-feed-comp-note">{c.spicy}</span>
                  <span className="den-mono">{c.points}</span>
                </div>
              );
            })}
        </div>
      )}
      {feed.next && <div className="den-feed-next">Next: {feed.next}</div>}
    </section>
  );
}
