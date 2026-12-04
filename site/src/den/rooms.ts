// Building map for The Den. Every coordinate is a percentage of the room's
// backdrop image (1344 x 752), so it scales with the scene at any size.
// Phase 2 drops animated agents onto `seats`, matched by `role`.

export type Kind = "work" | "play" | "lounge" | "decor";
export type Role = "boss" | "director" | "analyst" | "owner" | "reception" | "guest";

export type Station = {
  id: string;
  name: string;
  kind: Kind;
  blurb: string;
  box: [number, number, number, number]; // left, top, width, height
};

export type Seat = {
  id: string;
  station: string;
  label: string;
  role: Role;
  x: number; // feet position
  y: number;
  facing: "left" | "right";
};

export type Flair = {
  title: string;
  sub: string;
  colors: [string, string, string];
  emblem: string;
};

export type Pose = "front" | "talk" | "walk1" | "walk2" | "back" | "sit";
export const POSES: Pose[] = ["front", "talk", "walk1", "walk2", "back", "sit"];

export type Staff = {
  id: string;
  name: string;
  role: "boss" | "director" | "analyst" | "reception" | "guest";
  title: string;
  bio: string;
  sprite: string; // 6-frame strip, 16x24 per frame, in POSES order
  seat: string;
  pose: Pose;
  behindCounter?: boolean; // hide the legs behind a bar or desk
};

export type Room = {
  id: string;
  name: string;
  floor: string;
  tagline: string;
  accent: string;
  image: string | null; // null = still under construction
  team?: { director: number; analysts: number };
  staff?: Staff[];
  sheet?: string;
  flair?: Flair;
  stations: Station[];
  seats: Seat[];
};

export const SCENE = { width: 1344, height: 752 } as const;

function sportRoom(
  id: string,
  name: string,
  tagline: string,
  accent: string,
  image: string | null,
  wallFeature: { name: string; blurb: string },
  flair?: Flair,
): Room {
  return {
    id,
    name,
    floor: "Sport floor",
    tagline,
    accent,
    image,
    flair,
    team: { director: 1, analysts: 4 },
    stations: [
      { id: "screens", name: "Big Board", kind: "work", blurb: "Live games, line movement and the slate of the day.", box: [32, 8, 35, 28] },
      { id: "wall", name: wallFeature.name, kind: "decor", blurb: wallFeature.blurb, box: [15, 20, 16, 22] },
      { id: "director", name: "Director's desk", kind: "work", blurb: "Raised desk where the director reviews every pick before it goes to the boardroom.", box: [68, 30, 26, 21] },
      { id: "desk-a", name: "Analyst desk A", kind: "work", blurb: "Analyst station. Dual monitors for game logs, matchups and props.", box: [18, 47, 21, 19] },
      { id: "desk-b", name: "Analyst desk B", kind: "work", blurb: "Analyst station. Dual monitors for lines, injuries and trends.", box: [59, 47, 22, 19] },
      { id: "desk-c", name: "Analyst desk C", kind: "work", blurb: "Analyst station. Dual monitors for parlays and correlation checks.", box: [11, 65, 24, 28] },
      { id: "desk-d", name: "Analyst desk D", kind: "work", blurb: "Analyst station. Dual monitors for weather, travel and situational spots.", box: [62, 65, 25, 28] },
    ],
    seats: [
      { id: "director-chair", station: "director", label: "Director's chair", role: "director", x: 82, y: 43, facing: "left" },
      { id: "analyst-a", station: "desk-a", label: "Analyst A", role: "analyst", x: 28, y: 64, facing: "left" },
      { id: "analyst-b", station: "desk-b", label: "Analyst B", role: "analyst", x: 71, y: 64, facing: "left" },
      { id: "analyst-c", station: "desk-c", label: "Analyst C", role: "analyst", x: 24, y: 90, facing: "left" },
      { id: "analyst-d", station: "desk-d", label: "Analyst D", role: "analyst", x: 76, y: 90, facing: "left" },
      { id: "huddle", station: "screens", label: "Huddle spot by the Big Board", role: "guest", x: 50, y: 56, facing: "right" },
    ],
  };
}


export const ROOMS: Room[] = [
  {
    id: "lobby",
    name: "The Den",
    floor: "Your office",
    tagline: "Your personal office and the front of the building. Kiko runs the bar and the front desk.",
    accent: "#ff3ea5",
    image: "/assets/den.png",
    stations: [
      { id: "big-board", name: "The Big Board", kind: "work", blurb: "Six-screen video wall for live games, line movement and the slate of the day.", box: [32, 10, 33, 28] },
      { id: "desk-1", name: "Desk 1", kind: "work", blurb: "Spare desk for visiting analysts.", box: [2, 46, 21, 30] },
      { id: "desk-2", name: "Desk 2", kind: "work", blurb: "Spare desk for visiting analysts.", box: [15, 36, 15, 23] },
      { id: "neon", name: "The Den sign", kind: "decor", blurb: "House lights. When the sign is on, the building is open for research.", box: [17, 10, 14, 9] },
      { id: "dartboard", name: "Dartboard", kind: "play", blurb: "Cabinet board for settling arguments about who had the better read.", box: [17, 20, 14, 15] },
      { id: "reception", name: "Reception", kind: "lounge", blurb: "Front of house. A receptionist will greet you here in a later phase.", box: [36, 64, 24, 28] },
      { id: "pinball", name: "Pinball machine", kind: "play", blurb: "Arcade table for cooling off between slates.", box: [66, 25, 9, 28] },
      { id: "fridge", name: "Bar fridge", kind: "lounge", blurb: "Glass-door fridge, always stocked.", box: [74, 23, 9, 26] },
      { id: "bar", name: "The bar", kind: "lounge", blurb: "Kiko's bar. Three stools, a top shelf, and every message from Tash on a pink sticky note.", box: [83, 13, 17, 41] },
      { id: "lounge", name: "Lounge", kind: "lounge", blurb: "Chesterfield sofa and coffee table for film study and big games.", box: [67, 56, 33, 35] },
    ],
    seats: [
      { id: "reception-spot", station: "reception", label: "Front desk", role: "reception", x: 48, y: 80, facing: "right" },
      { id: "behind-bar", station: "bar", label: "Behind the bar", role: "reception", x: 92, y: 48, facing: "left" },
      { id: "desk-1-chair", station: "desk-1", label: "Desk 1 chair", role: "guest", x: 17, y: 73, facing: "left" },
      { id: "desk-2-chair", station: "desk-2", label: "Desk 2 chair", role: "guest", x: 25, y: 57, facing: "left" },
      { id: "oche", station: "dartboard", label: "Dart throw line", role: "guest", x: 36, y: 56, facing: "left" },
      { id: "pinball-spot", station: "pinball", label: "At the pinball machine", role: "guest", x: 70, y: 58, facing: "right" },
      { id: "bar-stool", station: "bar", label: "Bar stool", role: "guest", x: 87, y: 57, facing: "right" },
      { id: "sofa-left", station: "lounge", label: "Sofa, left", role: "guest", x: 82, y: 74, facing: "left" },
      { id: "sofa-right", station: "lounge", label: "Sofa, right", role: "guest", x: 92, y: 75, facing: "left" },
    ],
  },
  sportRoom("nrl", "NRL Room", "Rugby league desk. Tri-colour pride for the Roosters.", "#e8323c", "/assets/nrl.png",
    { name: "Play whiteboard", blurb: "Set plays, kick chase patterns and edge defence notes." },
    { title: "Easts to Win", sub: "Sydney Roosters house", colors: ["#0b2a5b", "#e8323c", "#ffffff"], emblem: "🐓" }),
  sportRoom("nfl", "NFL Room", "Gridiron desk. Black and gold, Who Dat Nation.", "#d3bc8d", "/assets/nfl.png",
    { name: "Chalkboard", blurb: "X and O diagrams for coverage reads and red zone tendencies." },
    { title: "Who Dat", sub: "New Orleans Saints house", colors: ["#101820", "#d3bc8d", "#ffffff"], emblem: "⚜" }),
  sportRoom("nba", "NBA Room", "Hoops desk under the northern lights. Timberwolves country.", "#5bbad5", "/assets/nba.png",
    { name: "Play whiteboard", blurb: "Pick and roll coverages, rotations and pace notes. The wolf mural keeps watch." }, { title: "Howl", sub: "Minnesota Timberwolves house", colors: ["#0c2340", "#236192", "#78be20"], emblem: "🐺" }),
  sportRoom("mlb", "MLB Room", "Baseball desk. Two-way greatness and a little bit of Banana Ball.", "#5ec8ff", "/assets/baseball.png",
    { name: "Vintage scoreboard", blurb: "Old-school line scores, plus the bat rack and signed balls." },
    { title: "Sho-Time", sub: "Ohtani corner · Banana Ball rules apply", colors: ["#1c3f94", "#f7d117", "#ffffff"], emblem: "⚾" }),
  sportRoom("nhl", "NHL Room", "Hockey desk with a knight in the corner. Go Knights Go.", "#b9975b", "/assets/nhl.png",
    { name: "Rink whiteboard", blurb: "Line combos, goalie starts and power play units. The knight in the corner approves." }, { title: "Go Knights Go", sub: "Vegas Golden Knights house", colors: ["#333f48", "#b9975b", "#000000"], emblem: "🛡" }),
  sportRoom("soccer", "Soccer Room", "Football desk. Arsenal sympathies, open to all leagues.", "#ef0107", "/assets/soccer.png",
    { name: "Scarf wall", blurb: "Red and white scarves from every away day." }, { title: "North London Corner", sub: "Arsenal leaning", colors: ["#ef0107", "#ffffff", "#063672"], emblem: "⚽" }),
  sportRoom("tennis", "Tennis Room", "Members only. Grass court green, white linen and old money.", "#9bd17a", "/assets/tennis.png",
    { name: "Trophy shelf", blurb: "Crossed rackets and silverware. Strictly whites only." }),
  sportRoom("ufc", "UFC Room", "Fight desk. Loud, funny and always arguing about the judges.", "#ff6b1a", "/assets/ufc.png",
    { name: "Belt wall", blurb: "The championship belt and a permanent question for the judges." }),
  {
    ...sportRoom("racing", "Racing Room", "Tash's room. Dogs and horses, one shared team she picked herself. Form guides, binoculars and a very chill vibe.", "#e7c66b", "/assets/racing.png", { name: "Form guide", blurb: "Today's runners, barriers and boxes. Chalked up by hand." }, { title: "Tash's Room", sub: "Hand-picked by the Head Boss", colors: ["#e7c66b", "#1e1e26", "#ffffff"], emblem: "🏇" }),
    floor: "Track floor",
  },
  sportRoom("cricket", "Cricket Room", "The pavilion. Tests, ODIs, T20 leagues and tea at the interval.", "#e8dec4", "/assets/cricket.png",
    { name: "Bats and stumps", blurb: "Crossed willow over a set of stumps, and a ball that's seen some overs." }),
  {
    id: "boardroom",
    name: "Boardroom",
    floor: "Top floor",
    tagline: "Directors bring their final picks here. The head chair is yours.",
    accent: "#f2c14e",
    image: "/assets/boardroom.png",
    stations: [
      { id: "slip", name: "Final picks screen", kind: "work", blurb: "Where each director presents their approved picks to the boss.", box: [33, 12, 37, 33] },
      { id: "table", name: "Boardroom table", kind: "work", blurb: "Eight chairs for the sport directors, one head chair for you.", box: [15, 50, 68, 26] },
      { id: "head", name: "The head chair", kind: "work", blurb: "Your seat. Final approval happens here.", box: [80, 44, 13, 32] },
      { id: "trophies", name: "Trophy wall", kind: "decor", blurb: "Hardware from every sport floor.", box: [17, 12, 14, 34] },
      { id: "cart", name: "Whisky cart", kind: "lounge", blurb: "For toasting a winning slip.", box: [0, 44, 14, 28] },
    ],
    seats: [
      { id: "owner", station: "head", label: "Your head chair", role: "owner", x: 86, y: 66, facing: "left" },
      { id: "boss-spot", station: "head", label: "Head Boss, at your right hand", role: "boss", x: 77, y: 74, facing: "left" },
      { id: "dir-1", station: "table", label: "Director seat 1", role: "director", x: 29, y: 55, facing: "left" },
      { id: "dir-2", station: "table", label: "Director seat 2", role: "director", x: 42, y: 55, facing: "left" },
      { id: "dir-3", station: "table", label: "Director seat 3", role: "director", x: 54, y: 55, facing: "left" },
      { id: "dir-4", station: "table", label: "Director seat 4", role: "director", x: 65, y: 55, facing: "left" },
      { id: "dir-5", station: "table", label: "Director seat 5", role: "director", x: 26, y: 82, facing: "left" },
      { id: "dir-6", station: "table", label: "Director seat 6", role: "director", x: 41, y: 82, facing: "left" },
      { id: "dir-7", station: "table", label: "Director seat 7", role: "director", x: 56, y: 82, facing: "left" },
      { id: "dir-8", station: "table", label: "Director seat 8", role: "director", x: 72, y: 82, facing: "left" },
    ],
  },
  {
    id: "breakroom",
    name: "Break Room",
    floor: "Ground floor",
    tagline: "Where analysts from every sport hang out, trade notes and make friends.",
    accent: "#ff6b5b",
    image: "/assets/breakroom.png",
    stations: [
      { id: "kitchen", name: "Kitchenette", kind: "lounge", blurb: "Coffee machine, microwave and the office fridge.", box: [4, 17, 30, 34] },
      { id: "cork", name: "Corkboard", kind: "decor", blurb: "Notes, memes and the office calendar.", box: [34, 10, 15, 24] },
      { id: "standings", name: "Fantasy standings", kind: "decor", blurb: "The office fantasy league. Bragging rights only.", box: [49, 10, 16, 26] },
      { id: "pingpong", name: "Ping pong table", kind: "play", blurb: "Settles cross-sport rivalries.", box: [35, 45, 28, 17] },
      { id: "table", name: "Lunch table", kind: "lounge", blurb: "Four chairs for lunch and gossip.", box: [33, 60, 26, 27] },
      { id: "arcade", name: "Arcade cabinet", kind: "play", blurb: "High score board is hotly contested.", box: [66, 25, 8, 24] },
      { id: "vending", name: "Vending machine", kind: "lounge", blurb: "Snacks and energy drinks.", box: [74, 23, 9, 25] },
      { id: "couch", name: "Couch and TV", kind: "lounge", blurb: "Video games and whatever game is on.", box: [68, 46, 32, 34] },
    ],
    seats: [
      { id: "coffee", station: "kitchen", label: "At the coffee machine", role: "guest", x: 17, y: 56, facing: "left" },
      { id: "pong-left", station: "pingpong", label: "Ping pong, left end", role: "guest", x: 36, y: 62, facing: "right" },
      { id: "pong-right", station: "pingpong", label: "Ping pong, right end", role: "guest", x: 62, y: 62, facing: "left" },
      { id: "table-1", station: "table", label: "Lunch chair 1", role: "guest", x: 38, y: 70, facing: "right" },
      { id: "table-2", station: "table", label: "Lunch chair 2", role: "guest", x: 56, y: 70, facing: "left" },
      { id: "table-3", station: "table", label: "Lunch chair 3", role: "guest", x: 37, y: 86, facing: "right" },
      { id: "table-4", station: "table", label: "Lunch chair 4", role: "guest", x: 57, y: 86, facing: "left" },
      { id: "arcade-spot", station: "arcade", label: "At the arcade", role: "guest", x: 70, y: 52, facing: "right" },
      { id: "beanbag", station: "couch", label: "Beanbag", role: "guest", x: 65, y: 60, facing: "right" },
      { id: "couch-1", station: "couch", label: "Couch, left", role: "guest", x: 80, y: 70, facing: "right" },
      { id: "couch-2", station: "couch", label: "Couch, right", role: "guest", x: 89, y: 70, facing: "right" },
    ],
  },
];

const NRL_HIRED: Staff[] = [
  { id: "paddy", name: "Paddy", role: "director", title: "Director", bio: "Paddy Molloy. Ex first-grade hooker from Belmore who reads the ruck like a book. Bulldogs to the bone.", sprite: "/assets/sprites/nrl/paddy.png", seat: "huddle", pose: "front" },
  { id: "wei", name: "Wei", role: "analyst", title: "Analyst · Deputy director", bio: "Liang Wei. Box Hill data scientist who prices tries for a living. Storm fan. Runs the room when Paddy is out.", sprite: "/assets/sprites/nrl/wei.png", seat: "analyst-a", pose: "sit" },
  { id: "jarrah", name: "Jarrah", role: "analyst", title: "Analyst · Juniors and pathways", bio: "Jarrah Simpson. Wiradjuri development officer who knows every kid coming through. Souths through and through.", sprite: "/assets/sprites/nrl/jarrah.png", seat: "analyst-b", pose: "sit" },
  { id: "raine", name: "Raine", role: "analyst", title: "Analyst · Mentor", bio: "Raine Fitzgerald. Retired principal with 40 years of form guides in exercise books. Sharks fan and the room's mentor. Retires 9 Oct 2027.", sprite: "/assets/sprites/nrl/raine.png", seat: "analyst-c", pose: "sit" },
  { id: "mo", name: "Mo", role: "analyst", title: "Analyst · Referees and rules", bio: "Mohammed “Mo” Hamdan. Referee-stats lawyer from Concord who knows every whistle and every bunker call. Tash's pick for the fifth desk.", sprite: "/assets/sprites/nrl/mo.png", seat: "analyst-d", pose: "sit" },
];

const MLB_STAFF: Staff[] = [
  { id: "rafi", name: "Rafi", role: "director", title: "Director", bio: "Rafi Mejía. Dominican scout from San Pedro de Macorís who has signed big leaguers. Red Sox cap, never off.", sprite: "/assets/sprites/mlb/rafi.png", seat: "huddle", pose: "front" },
  { id: "naomi", name: "Naomi", role: "analyst", title: "Analyst · Deputy director", bio: "Dr Naomi Feldman. Ex front-office analyst from Park Slope: projections, platoons and pitch models. Mets fan.", sprite: "/assets/sprites/mlb/naomi.png", seat: "analyst-a", pose: "sit" },
  { id: "dale", name: "Dale", role: "analyst", title: "Analyst · Parks and weather", bio: "Dale Rourke. Ex groundskeeper from Kansas City who knows every ballpark's dirt, grass and wind. Royals cap.", sprite: "/assets/sprites/mlb/dale.png", seat: "analyst-b", pose: "sit" },
  { id: "cody", name: "Cody", role: "analyst", title: "Analyst · Showman and props", bio: "Cody “Bananas” Brinkley. Banana Ball showman from Savannah, yellow from cap to sneakers, sneaky good at props.", sprite: "/assets/sprites/mlb/cody.png", seat: "analyst-c", pose: "sit" },
  { id: "gus", name: "Gus", role: "guest", title: "Mentor · Visits Mon, Wed, Fri", bio: "Gus Pappas, 63. Cody's part-time mentor, in on Monday, Wednesday and Friday evenings. Cubs-blue cardigan and a story for every pitch count.", sprite: "/assets/sprites/mlb/gus.png", seat: "director-chair", pose: "front" },
  { id: "jake", name: "Jake", role: "analyst", title: "Analyst · Lines and steam", bio: "Jake “Steam” Kowalski. Ex Vegas line maker from Chicago's South Side who went broke and came back. Smells steam before it moves.", sprite: "/assets/sprites/mlb/jake.png", seat: "analyst-d", pose: "sit" },
];

const NHL_STAFF: Staff[] = [
  { id: "matty", name: "Matty", role: "director", title: "Director", bio: "Matías “Matty” Ortega. The 22-year-old analytics prodigy from Phoenix, and the youngest director in the building.", sprite: "/assets/sprites/nhl/matty.png", seat: "huddle", pose: "front" },
  { id: "marc-andre", name: "Marc-André", role: "analyst", title: "Analyst · Deputy director", bio: "Marc-André Gagnon. Québécois video coach from Trois-Rivières who reads systems. Habs red. Runs the room when Matty is out.", sprite: "/assets/sprites/nhl/marc-andre.png", seat: "analyst-a", pose: "sit" },
  { id: "darnell", name: "Darnell", role: "analyst", title: "Analyst · Goaltending", bio: "Darnell Jefferson. Ex-goalie from Scarborough who owns the goaltending edge. Leafs fan.", sprite: "/assets/sprites/nhl/darnell.png", seat: "analyst-b", pose: "sit" },
  { id: "kayla", name: "Kayla", role: "analyst", title: "Analyst · Shots and props", bio: "Kayla Morningstar. Cree ex-PWHL defender from Prince Albert who prices shots on goal. Oilers through and through.", sprite: "/assets/sprites/nhl/kayla.png", seat: "analyst-c", pose: "sit" },
  { id: "sanna", name: "Sanna", role: "analyst", title: "Analyst · Expected goals", bio: "Dr Sanna Virtanen. Finnish expected-goals modeller from Tampere. Tash's pick for the fifth desk. Birthday 6 December.", sprite: "/assets/sprites/nhl/sanna.png", seat: "analyst-d", pose: "sit" },
];

const RACING_STAFF: Staff[] = [
  { id: "wazza", name: "Wazza", role: "director", title: "Director", bio: "Warwick “Wazza” Hayes. Scone strapper turned ratings man, with forty years around stables and the dogs. Pencil behind the ear.", sprite: "/assets/sprites/racing/wazza.png", seat: "huddle", pose: "front" },
  { id: "ahmed", name: "Ahmed", role: "analyst", title: "Analyst · Deputy director", bio: "Ahmed Yousef. Ex wagering trader who prices every runner before the market does. Runs the room when Wazza is out.", sprite: "/assets/sprites/racing/ahmed.png", seat: "analyst-a", pose: "sit" },
  { id: "anjali", name: "Anjali", role: "analyst", title: "Analyst · Fitness and vet", bio: "Dr Anjali Rao. Equine vet from Hyderabad who reads fitness from a parade lap.", sprite: "/assets/sprites/racing/anjali.png", seat: "analyst-b", pose: "sit" },
  { id: "lenny", name: "Lenny", role: "analyst", title: "Analyst · Greyhounds", bio: "Lenny Mifsud. Greyhound man from a Maltese racing family who knows every box, bend and trainer.", sprite: "/assets/sprites/racing/lenny.png", seat: "analyst-c", pose: "sit" },
  { id: "aiko", name: "Aiko", role: "analyst", title: "Analyst · Speed maps", bio: "Aiko Fujimoto. Ex-jockey from Kyoto who reads speed maps: who leads, who sits and who gets trapped.", sprite: "/assets/sprites/racing/aiko.png", seat: "analyst-d", pose: "sit" },
];

const UFC_STAFF: Staff[] = [
  { id: "ray", name: "Ray", role: "director", title: "Director", bio: "Ray Delgado. New Mexico fight coach who reads styles like scripture. Has opinions about every judge.", sprite: "/assets/sprites/ufc/ray.png", seat: "huddle", pose: "front" },
  { id: "tank", name: "Tank", role: "analyst", title: "Analyst · Deputy director", bio: "Dennis “Tank” Moloney. Ex-bouncer and boxing trainer from Geelong who laughs like a foghorn. Runs the room when Ray is out.", sprite: "/assets/sprites/ufc/tank.png", seat: "analyst-a", pose: "sit" },
  { id: "tav", name: "Tav", role: "analyst", title: "Analyst · Fight camps", bio: "Tav Leaupepe. Samoan ex-pro heavyweight from Logan who knows every camp, coach and injury nobody is admitting to.", sprite: "/assets/sprites/ufc/tav.png", seat: "analyst-b", pose: "sit" },
  { id: "carla", name: "Carla", role: "analyst", title: "Analyst · Grappling", bio: "Carla Ferreira. BJJ black belt who prices submissions and knows how long anyone survives on their back.", sprite: "/assets/sprites/ufc/carla.png", seat: "analyst-c", pose: "sit" },
  { id: "hannah", name: "Hannah", role: "analyst", title: "Analyst · Weight cuts", bio: "Dr Hannah Okafor. Fight dietitian who reads weight cuts from the scales. Tash's pick for the room.", sprite: "/assets/sprites/ufc/hannah.png", seat: "analyst-d", pose: "sit" },
];

const SOCCER_STAFF: Staff[] = [
  { id: "luis", name: "Luis", role: "director", title: "Director", bio: "Luis Etxeberria. Basque scout from Bilbao who reads tactics like a chess game. Grey beard, red scarf, dry wit.", sprite: "/assets/sprites/soccer/luis.png", seat: "huddle", pose: "front" },
  { id: "jiwoo", name: "Ji-woo", role: "analyst", title: "Analyst · Deputy director", bio: "Dr Park Ji-woo. Bundesliga data scientist from Suwon: pressing maps and xG. Runs the room when Luis is out.", sprite: "/assets/sprites/soccer/jiwoo.png", seat: "analyst-a", pose: "sit" },
  { id: "kenny", name: "Kenny", role: "analyst", title: "Analyst · Asian handicaps", bio: "Kenny Wong. Hong Kong Asian handicap trader from Kowloon. Quarter-goal lines are his native language.", sprite: "/assets/sprites/soccer/kenny.png", seat: "analyst-b", pose: "sit" },
  { id: "callum", name: "Callum", role: "analyst", title: "Analyst · Set pieces", bio: "Callum Reid. Glasgow set-piece analyst from Govan: corners, free kicks and long throws. Celtic green.", sprite: "/assets/sprites/soccer/callum.png", seat: "analyst-c", pose: "sit" },
  { id: "samira", name: "Samira", role: "analyst", title: "Analyst · Referees", bio: "Samira Benali. The Gooner from Saint-Denis who knows every referee's card rate by heart. The one Arsenal fan in the room.", sprite: "/assets/sprites/soccer/samira.png", seat: "analyst-d", pose: "sit" },
];

const SOCCER_STAFF: Staff[] = [
  { id: "luis", name: "Luis", role: "director", title: "Director", bio: "Luis Etxeberria. Basque scout from Bilbao who reads tactics like a chess game. Grey beard, red scarf, dry wit.", sprite: "/assets/sprites/soccer/luis.png", seat: "huddle", pose: "front" },
  { id: "jiwoo", name: "Ji-woo", role: "analyst", title: "Analyst · Deputy director", bio: "Dr Park Ji-woo. Bundesliga data scientist from Suwon: pressing maps and xG. Runs the room when Luis is out.", sprite: "/assets/sprites/soccer/jiwoo.png", seat: "analyst-a", pose: "sit" },
  { id: "kenny", name: "Kenny", role: "analyst", title: "Analyst · Asian handicaps", bio: "Kenny Wong. Hong Kong Asian handicap trader from Kowloon. Quarter-goal lines are his native language.", sprite: "/assets/sprites/soccer/kenny.png", seat: "analyst-b", pose: "sit" },
  { id: "callum", name: "Callum", role: "analyst", title: "Analyst · Set pieces", bio: "Callum Reid. Glasgow set-piece analyst from Govan: corners, free kicks and long throws. Celtic green.", sprite: "/assets/sprites/soccer/callum.png", seat: "analyst-c", pose: "sit" },
  { id: "samira", name: "Samira", role: "analyst", title: "Analyst · Referees", bio: "Samira Benali. The Gooner from Saint-Denis who knows every referee's card rate by heart. The one Arsenal fan in the room.", sprite: "/assets/sprites/soccer/samira.png", seat: "analyst-d", pose: "sit" },
];

const CRICKET_STAFF: Staff[] = [
  { id: "marlon", name: "Marlon", role: "director", title: "Director", bio: "Marlon Clarke. Bajan ex-curator from Bridgetown who reads the pitch before the toss.", sprite: "/assets/sprites/cricket/marlon.png", seat: "huddle", pose: "front" },
  { id: "rahul", name: "Rahul", role: "analyst", title: "Analyst · Deputy director", bio: "Rahul Menon. Ex Ranji player from Kochi who ran an IPL analysis team. Royals pink. Runs the room when Marlon is out.", sprite: "/assets/sprites/cricket/rahul.png", seat: "analyst-a", pose: "sit" },
  { id: "fatima", name: "Fatima", role: "analyst", title: "Analyst · Ball-by-ball model", bio: "Dr Fatima Qureshi. Statistician from Lahore with a ball-by-ball model for every format.", sprite: "/assets/sprites/cricket/fatima.png", seat: "analyst-b", pose: "sit" },
  { id: "immy", name: "Immy", role: "analyst", title: "Analyst · First hire", bio: "Immy Blackwood. Hackney cricket analyst who switched to baseball and came back. The pavilion's first hire.", sprite: "/assets/sprites/cricket/immy.png", seat: "analyst-c", pose: "sit" },
  { id: "thandi", name: "Thandi", role: "analyst", title: "Analyst · Player markets", bio: "Thandi Nkosi. Soweto analyst who owns player markets: runs, wickets and sixes. Tash's pick for the fifth desk.", sprite: "/assets/sprites/cricket/thandi.png", seat: "analyst-d", pose: "sit" },
];

const TENNIS_STAFF: Staff[] = [
  { id: "kwame", name: "Kwame", role: "director", title: "Director", bio: "Kwame Asante. Point-by-point modeller from Kumasi via Croydon, with an Imperial College stats PhD. Sings in a church choir and argues cricket with the vicar.", sprite: "/assets/sprites/tennis/kwame.png", seat: "huddle", pose: "front" },
  { id: "lucia", name: "Lucía", role: "analyst", title: "Analyst · Deputy director", bio: "Lucía Ferrer. Mallorcan clay-court coach, top-200 WTA before her shoulder went at 25, then 12 years coaching juniors and pros.", sprite: "/assets/sprites/tennis/lucia.png", seat: "analyst-a", pose: "sit" },
  { id: "yuki", name: "Yuki", role: "analyst", title: "Analyst · Challenger tour", bio: "Yuki Tanabe. Ex-Challenger grinder from Fukuoka who peaked at No. 312. Knows every small-town draw and never goes anywhere without his omamori charm.", sprite: "/assets/sprites/tennis/yuki.png", seat: "analyst-b", pose: "sit" },
  { id: "jasper", name: "Jasper", role: "analyst", title: "Analyst · Weather", bio: "Jasper Nguyen. Ex Bureau of Meteorology forecaster from Cabramatta who bets the wind, heat, humidity and roofs.", sprite: "/assets/sprites/tennis/jasper.png", seat: "analyst-c", pose: "sit" },
  { id: "rosa", name: "Rosa", role: "analyst", title: "Analyst · Draws and schedules", bio: "Rosa Villanueva. Ex tournament director from Guadalajara with 14 years running order of play. Knows who's tired and who's been scheduled to lose.", sprite: "/assets/sprites/tennis/rosa.png", seat: "analyst-d", pose: "sit" },
];

const NBA_STAFF: Staff[] = [
  { id: "zara", name: "Zara", role: "director", title: "Director", bio: "Zara Haddad. Ex-bookie NBA trader from Bankstown: nine years setting the lines, now she beats them. Runs the best iftar spread in the building.", sprite: "/assets/sprites/nba/zara.png", seat: "huddle", pose: "front" },
  { id: "gunnar", name: "Gunnar", role: "analyst", title: "Analyst · Deputy director", bio: "Gunnar Lindqvist. Minnesota advance scout with 22 years of reports for coaches. Quiet Lutheran, hotdish on Sundays, knows every Wolves set by heart.", sprite: "/assets/sprites/nba/gunnar.png", seat: "analyst-a", pose: "sit" },
  { id: "matej", name: "Matej", role: "analyst", title: "Analyst · Lineup data", bio: "Matej Kos. Slovenian lineup-data nerd and ex EuroLeague club analyst who watched a teenage Luka up close.", sprite: "/assets/sprites/nba/matej.png", seat: "analyst-b", pose: "sit" },
  { id: "aaliyah", name: "Aaliyah", role: "analyst", title: "Analyst · Player props", bio: "Aaliyah Brooks. UConn, then six pro seasons overseas until her knee quit. Sports-science masters, now hunting player props.", sprite: "/assets/sprites/nba/aaliyah.png", seat: "analyst-c", pose: "sit" },
  { id: "danny", name: "Danny", role: "analyst", title: "Analyst · Minutes and usage", bio: "Danny Reyes. Bronx daily-fantasy grinder who paid for college with DFS wins. Projects minutes faster than anyone. Knicks forever.", sprite: "/assets/sprites/nba/danny.png", seat: "analyst-d", pose: "sit" },
];

const NFL_STAFF: Staff[] = [
  { id: "remy", name: "Rémy", role: "director", title: "Director", bio: "Rémy “Boudin” Thibodeaux. Cajun trench coach from bayou country, 26 years of high-school football and two state titles. Says a Hail Mary before kickoff.", sprite: "/assets/sprites/nfl/remy.png", seat: "huddle", pose: "front" },
  { id: "priya-v", name: "Priya", role: "analyst", title: "Analyst · Deputy director", bio: "Priya Venkataraman. The analytics assassin: a stats PhD who used to price games for the books and now beats the line. Runs the room when Rémy is out.", sprite: "/assets/sprites/nfl/priya-v.png", seat: "analyst-a", pose: "sit" },
  { id: "earl", name: "Earl", role: "analyst", title: "Analyst · Injuries", bio: "Earl “Big Smoke” Washington. Ex Arena defensive tackle and 20-year college physio. Spots a bad ankle in warm-ups and runs a smokehouse stall at Penrith markets.", sprite: "/assets/sprites/nfl/earl.png", seat: "analyst-b", pose: "sit" },
  { id: "brett", name: "Brett", role: "analyst", title: "Analyst · Contrarian", bio: "Brett Calloway. Ex hedge-fund volatility trader and long-suffering Falcons fan. Bets against the crowd and argues with everyone.", sprite: "/assets/sprites/nfl/brett.png", seat: "analyst-c", pose: "sit" },
  { id: "theo", name: "Theo", role: "analyst", title: "Analyst · Player props", bio: "Theo Okonkwo. Peckham's prop-bet prodigy who fell for the NFL at Wembley aged 14. LSE economics and a tracked record on player props.", sprite: "/assets/sprites/nfl/theo.png", seat: "analyst-d", pose: "sit" },
];

const NRL_STAFF: Staff[] = [
  { id: "gazza", name: "Gazza", role: "director", title: "Director", bio: "Ex-coach, 30 years on the sideline. Calm, old school, demands receipts. Nothing reaches the boardroom without his sign-off.", sprite: "/assets/sprites/nrl/gazza.png", seat: "huddle", pose: "front" },
  { id: "bec", name: "Bec", role: "analyst", title: "Analyst · Models", bio: "The numbers brain. Builds a model for everything and trusts none of the hype. Bickers with Mick daily.", sprite: "/assets/sprites/nrl/bec.png", seat: "analyst-a", pose: "sit" },
  { id: "mick", name: "Mick", role: "analyst", title: "Analyst · Gut feel", bio: "Loud, funny, all hot takes. Reads form like nobody else. Best mates with Junior.", sprite: "/assets/sprites/nrl/mick.png", seat: "analyst-b", pose: "sit" },
  { id: "priya", name: "Priya", role: "analyst", title: "Analyst · Lines", bio: "Line shopper, always on the headset chasing the best price. Gazza trusts her numbers most.", sprite: "/assets/sprites/nrl/priya.png", seat: "analyst-c", pose: "sit" },
  { id: "junior", name: "Junior", role: "analyst", title: "Analyst · Team news", bio: "Former junior rep forward. Knows every injury and team list first. Team hype man, gentle giant.", sprite: "/assets/sprites/nrl/junior.png", seat: "analyst-d", pose: "sit" },
];

for (const r of ROOMS) {
  if (r.id === "lobby") {
    r.staff = [
      { id: "kiko", name: "Kiko", role: "reception", title: "Bartender · Front desk", bio: "Pink clown, Osaka-born and Gold Coast raised. Mixes your drinks, logs every message from Tash on a pink sticky note and gets the directors to the boardroom on time.", sprite: "/assets/sprites/lobby/kiko.png", seat: "behind-bar", pose: "front", behindCounter: true },
    ];
    r.sheet = "/assets/team-bar.png";
  }
  if (r.id === "boardroom") {
    r.staff = [
      { id: "tash", name: "Tash Boudreaux", role: "boss", title: "Head Boss", bio: "New Orleans to Newtown. Ex point guard and coach who runs every director like a locker room: nicknames, a brass bell for every winner, and no excuses. Love you, but I'll bench you.", sprite: "/assets/sprites/boss/tash.png", seat: "boss-spot", pose: "front" },
    ];
    r.sheet = "/assets/team-boss.png";
  }
  if (r.id === "tennis") {
    r.staff = TENNIS_STAFF;
    r.sheet = "/assets/team-tennis.png";
  }
  if (r.id === "nba") {
    r.staff = NBA_STAFF;
    r.sheet = "/assets/team-nba.png";
  }
  if (r.id === "nfl") {
    r.staff = NFL_STAFF;
    r.sheet = "/assets/team-nfl.png";
  }
  // The old Gazza/Bec/Mick/Priya/Junior set was a style preview only.
  void NRL_STAFF;
  if (r.id === "nrl") {
    r.staff = NRL_HIRED;
    r.sheet = "/assets/team-nrl.png";
  }
  if (r.id === "mlb") {
    r.staff = MLB_STAFF;
    r.sheet = "/assets/team-mlb.png";
  }
  if (r.id === "nhl") {
    r.staff = NHL_STAFF;
    r.sheet = "/assets/team-nhl.png";
  }
  if (r.id === "racing") {
    r.staff = RACING_STAFF;
    r.sheet = "/assets/team-racing.png";
  }
  if (r.id === "ufc") {
    r.staff = UFC_STAFF;
    r.sheet = "/assets/team-ufc.png";
  }
  if (r.id === "soccer") {
    r.staff = SOCCER_STAFF;
    r.sheet = "/assets/team-soccer.png";
  }
  if (r.id === "soccer") {
    r.staff = SOCCER_STAFF;
    r.sheet = "/assets/team-soccer.png";
  }
  if (r.id === "cricket") {
    r.staff = CRICKET_STAFF;
    r.sheet = "/assets/team-cricket.png";
  }
}

export const ROOM_IDS = ROOMS.map((r) => r.id);
