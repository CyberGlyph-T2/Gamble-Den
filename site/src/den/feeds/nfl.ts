// NFL room feed. Regenerated after every room session from crew/nfl/ (see crew/nfl/PLAYBOOK.md).
// Research, not guarantees. Units are paper units.

export type Speaker = { id: string; name: string; role: string; color: string };
export type Line = { who: string; text: string };
export type Pick = { pick: string; line: string; stake: string; status: "approved" | "hold" | "rejected"; by: string; why: string };
export type Feed = {
  room: string;
  session: number;
  title: string;
  when: string;
  speakers: Speaker[];
  headline: string;
  watch: { game: string; lesson: string }[];
  chatter: Line[];
  card: Pick[];
  directorNote: string;
  bossNote: string;
  comp: { id: string; points: number; spicy: string }[];
  record: string;
  next: string;
};

export const NFL_FEED: Feed = {
  room: "nfl",
  session: 1,
  title: "Session 1 · Week 13",
  when: "Sat 5 Dec 2026",
  speakers: [
    { id: "remy", name: "Rémy", role: "Director", color: "#d3bc8d" },
    { id: "priya", name: "Priya", role: "Deputy", color: "#9b7bff" },
    { id: "earl", name: "Earl", role: "Injuries + weather", color: "#ffb52e" },
    { id: "brett", name: "Brett", role: "Market", color: "#e8323c" },
    { id: "theo", name: "Theo", role: "Props", color: "#2ec4b6" },
    { id: "tash", name: "Tash", role: "Head Boss", color: "#ff7ab6" },
  ],
  headline: "First night in the room. Three replays, six pitches, three picks approved, one on hold.",
  watch: [
    { game: "Chiefs 17, Rams 10 (TNF)", lesson: "Short-week prime time: lean unders. Stafford threw for 126 yards." },
    { game: "Bears 39, Lions 35 (Thanksgiving)", lesson: "Gibbs ran for 205 yards on national TV, so his price will be inflated." },
    { game: "Bengals 19, Saints 9", lesson: "Saints D has held 5 straight teams to 22 or fewer. Saints O went 0 for 4 on fourth down. Lean unders." },
  ],
  chatter: [
    { who: "remy", text: "First day, bébés. Tonight we argue. Then we eat. Then we argue again." },
    { who: "brett", text: "It's a humility mug. You of all people should want one this week. Saints are 3-8." },
    { who: "remy", text: "Earl, pass me the hot sauce before I do something un-Catholic." },
    { who: "earl", text: "Young man, put the phone away. The injury report isn't final till Friday." },
    { who: "theo", text: "It's Saturday here, Earl." },
    { who: "earl", text: "It's Friday where it counts." },
    { who: "priya", text: "Fourth-and-4 from the 33? I did my whole PhD on this. Going for it isn't automatically wrong." },
    { who: "remy", text: "Cher, I coached 26 years. You kick it." },
    { who: "priya", text: "Cool story. What's the sample size?" },
    { who: "remy", text: "Two times from the one-yard line. My under-16s would've got in." },
    { who: "brett", text: "Everyone saw 205 yards on Thanksgiving. Remember that when you look at his line." },
    { who: "remy", text: "The Bears' whole plan runs straight into a brick wall. The line forgot that." },
    { who: "brett", text: "...That's actually a fair point." },
    { who: "priya", text: "Logging that. Brett conceded a point to Rémy on day one." },
    { who: "earl", text: "I'm praying for Rudolph's ankles, young man. There's a difference." },
    { who: "priya", text: "Pull up a chair, Theo. Bring your sample sizes." },
  ],
  card: [
    { pick: "Packers at Saints UNDER 44.5", line: "-115", stake: "1u", status: "approved", by: "Priya", why: "Saints D has held 5 straight teams to 22 or fewer, GB unders are 8-3, and both offensive lines are banged up." },
    { pick: "Jaguars +3.5 at Bears", line: "-112", stake: "1u", status: "approved", by: "Brett", why: "The Thanksgiving miracle is priced in. JAX is #1 against the run and CHI leans on the ground. Check the wind and Caleb on game morning." },
    { pick: "Gibbs over rushing yards", line: "only at 89.5 or lower", stake: "0.5u", status: "approved", by: "Theo", why: "1,303 yds and 16 rushing TDs against a Falcons team on a four-game skid. Pass if the line is priced off Thanksgiving." },
    { pick: "Steelers +3 vs Texans (SNF)", line: "+3 only", stake: "TBD", status: "hold", by: "Earl / Brett", why: "Houston's pass rush could be gutted. Waiting for the final injury report." },
    { pick: "Lions -5.5", line: "", stake: "", status: "rejected", by: "Brett", why: "It's Brett's own team's game, and DET lost LB Jack Campbell to IR." },
    { pick: "Olave over receiving yards", line: "", stake: "", status: "rejected", by: "Theo", why: "It works against the Saints under. No betting against ourselves." },
  ],
  directorNote:
    "Cap, three picks and one on hold. Best one's the Saints under, and it hurts me to say so. Don't bet more than you can lose, cher. And if we lose, we don't chase. We go home and make gumbo.",
  bossNote: "Mmhm. Clean card. One sent back for the right reason. Theo, baby, phone down.",
  comp: [
    { id: "remy", points: 0, spicy: "Tipped his Saints. Will sleep like a baby." },
    { id: "priya", points: 0, spicy: "Pure chalk. 'Tell me I'm boring after I win.'" },
    { id: "earl", points: 0, spicy: "Tipped the Steelers. Between him and the Lord." },
    { id: "brett", points: 0, spicy: "Tipped the Falcons. 'Asymmetric upside.'" },
    { id: "theo", points: 0, spicy: "Duval, innit. Took the Jags." },
  ],
  record: "0-0 · 2.5u live, 1 on hold",
  next: "Saturday night: Earl's final injury board, Chicago's wind, the Steelers decision.",
};

export const FEEDS: Record<string, Feed> = { nfl: NFL_FEED };
