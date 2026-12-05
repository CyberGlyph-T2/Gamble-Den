// Room feed shape. Source of truth is crew/feeds/<room>.json in the GitHub repo.
export type Speaker = { id: string; name: string; role: string; color: string };
export type Line = { who: string; text: string };
export type Pick = {
  pick: string;
  line: string;
  stake: string;
  status: "approved" | "hold" | "rejected";
  by: string;
  why: string;
};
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
  postedAt?: string; // ISO time the session was written
  dripMinutes?: number; // minutes between chat lines appearing (live feel)
};
