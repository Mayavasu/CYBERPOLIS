from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Optional


STAT_LABELS = {
    "culture": "Culture",
    "order": "Order",
    "innovation": "Innovation",
    "energy": "Energy",
}

STATS = ("culture", "order", "innovation", "energy")


@dataclass(frozen=True)
class Choice:
    id: str
    label: str
    outcome: str
    delta: Dict[str, int]


@dataclass(frozen=True)
class Activity:
    id: str
    prompt: str
    choices: List[Choice]


@dataclass(frozen=True)
class District:
    id: str
    name: str
    blurb: str
    tone: str
    x: float
    y: float
    activities: List[Activity] = field(default_factory=list)


DISTRICTS: List[District] = [
    District(
        id="game-district",
        name="Game District",
        blurb="Arcades hum, leaderboards flicker, and play is serious business.",
        tone="Neon courts and controller glow along the avenue.",
        x=18,
        y=28,
        activities=[
            Activity(
                id="pick-a-table",
                prompt="A street tournament is forming. How do you join in?",
                choices=[
                    Choice(
                        "solo-queue",
                        "Queue solo and trust your skill",
                        "Your name climbs a local board. Rivalries sharpen overnight.",
                        {"energy": 1, "culture": 1},
                    ),
                    Choice(
                        "crew-up",
                        "Crew up with strangers at the counter",
                        "A new squad forms. Culture spreads one match at a time.",
                        {"culture": 2},
                    ),
                    Choice(
                        "spectate",
                        "Spectate and study the meta",
                        "You map every pattern. Innovation follows observation.",
                        {"innovation": 1, "order": 1},
                    ),
                ],
            )
        ],
    ),
    District(
        id="battle-arena",
        name="Battle Arena",
        blurb="Controlled conflict under bright lights—honor over chaos.",
        tone="Steel gates, roar of the crowd, rules etched in light.",
        x=42,
        y=18,
        activities=[
            Activity(
                id="arena-call",
                prompt="The Arena Master offers you a bout. What do you choose?",
                choices=[
                    Choice(
                        "fair-duel",
                        "Accept a fair duel",
                        "Order holds. The city cheers a clean contest.",
                        {"order": 2, "energy": 1},
                    ),
                    Choice(
                        "exhibition",
                        "Stage an exhibition for newcomers",
                        "Fresh talent finds the floor. Culture blooms in the stands.",
                        {"culture": 1, "energy": 1},
                    ),
                    Choice(
                        "decline",
                        "Decline and review the rulebook",
                        "You refine the code of combat. Innovation in restraint.",
                        {"order": 1, "innovation": 1},
                    ),
                ],
            )
        ],
    ),
    District(
        id="marketplace",
        name="Marketplace",
        blurb="Stalls, signal-barter, and stories traded with goods.",
        tone="Canopies of fabric and hologram tags drift over the lanes.",
        x=68,
        y=26,
        activities=[
            Activity(
                id="morning-stall",
                prompt="A vendor needs help setting the morning stall. You…",
                choices=[
                    Choice(
                        "price-fair",
                        "Help price goods fairly",
                        "Trust circulates with the coin. Order steadies trade.",
                        {"order": 2},
                    ),
                    Choice(
                        "story-sell",
                        "Write story-tags for each item",
                        "Buyers linger for the lore. Culture thickens the air.",
                        {"culture": 2},
                    ),
                    Choice(
                        "new-route",
                        "Suggest a smarter supply route",
                        "Goods arrive faster. Innovation oils the market.",
                        {"innovation": 2, "energy": 1},
                    ),
                ],
            )
        ],
    ),
    District(
        id="residential",
        name="Residential District",
        blurb="Homes stacked like quiet towers—life between the schedules.",
        tone="Warm windows, shared courtyards, soft evening chatter.",
        x=22,
        y=52,
        activities=[
            Activity(
                id="neighbor-ask",
                prompt="A neighbor asks for an evening favor. You…",
                choices=[
                    Choice(
                        "watch-plants",
                        "Watch their balcony garden",
                        "Green returns stronger. Culture roots in small care.",
                        {"culture": 1, "order": 1},
                    ),
                    Choice(
                        "block-meeting",
                        "Host a quick block meeting",
                        "Voices align. Order finds a neighborly shape.",
                        {"order": 2},
                    ),
                    Choice(
                        "quiet-night",
                        "Keep a quiet night in",
                        "Rest recharges the block. Energy waits for morning.",
                        {"energy": 1},
                    ),
                ],
            )
        ],
    ),
    District(
        id="sports-zone",
        name="Sports Zone",
        blurb="Tracks, courts, and bodies in motion under open sky panels.",
        tone="Turf light, sprint lanes, scoreboards counting breath.",
        x=48,
        y=44,
        activities=[
            Activity(
                id="morning-lap",
                prompt="Dawn practice is open. How do you train?",
                choices=[
                    Choice(
                        "relay",
                        "Join a relay team",
                        "Hands meet on the baton. Culture and energy rise together.",
                        {"culture": 1, "energy": 2},
                    ),
                    Choice(
                        "solo-sprint",
                        "Sprint alone against the clock",
                        "You break your mark. Energy surges through the zone.",
                        {"energy": 2},
                    ),
                    Choice(
                        "coach-juniors",
                        "Coach the junior squad",
                        "Form and fairness stick. Order grows from the ground up.",
                        {"order": 1, "culture": 1},
                    ),
                ],
            )
        ],
    ),
    District(
        id="academy",
        name="Academy",
        blurb="Lecture halls and labs where citizens learn the city’s craft.",
        tone="Glass atriums, chalk-light boards, quiet focus.",
        x=72,
        y=48,
        activities=[
            Activity(
                id="open-seminar",
                prompt="An open seminar needs a closing thought. You…",
                choices=[
                    Choice(
                        "cite-history",
                        "Tie the lesson to city history",
                        "Memory becomes curriculum. Culture deepens.",
                        {"culture": 2},
                    ),
                    Choice(
                        "propose-experiment",
                        "Propose a live experiment",
                        "Students rush the lab. Innovation sparks.",
                        {"innovation": 2},
                    ),
                    Choice(
                        "clarify-rules",
                        "Clarify the academic code",
                        "Standards hold. Order steadies the halls.",
                        {"order": 2},
                    ),
                ],
            )
        ],
    ),
    District(
        id="parks",
        name="Parks and Recreation",
        blurb="Green belts and quiet paths between the hard lines of the city.",
        tone="Leaf canopy, soft paths, water catching sky.",
        x=12,
        y=72,
        activities=[
            Activity(
                id="park-hour",
                prompt="The park needs a caretaker for an hour. You…",
                choices=[
                    Choice(
                        "plant",
                        "Plant a civic grove sapling",
                        "Roots take hold. Culture grows under open sky.",
                        {"culture": 2, "energy": 1},
                    ),
                    Choice(
                        "path-clear",
                        "Clear the walking path",
                        "Routes stay open. Order and ease return.",
                        {"order": 1, "energy": 1},
                    ),
                    Choice(
                        "picnic-map",
                        "Map a new picnic meadow",
                        "People gather differently. Innovation in leisure.",
                        {"innovation": 1, "culture": 1},
                    ),
                ],
            )
        ],
    ),
    District(
        id="government",
        name="Government District",
        blurb="Chambers of deliberation where policy becomes tomorrow.",
        tone="Stone and signal glass, banners of civic duty.",
        x=38,
        y=68,
        activities=[
            Activity(
                id="civic-hearing",
                prompt="A public hearing opens the floor. You…",
                choices=[
                    Choice(
                        "speak-equity",
                        "Speak for equitable access",
                        "The motion gains weight. Culture shapes the vote.",
                        {"culture": 1, "order": 1},
                    ),
                    Choice(
                        "tighten-process",
                        "Tighten the process checklist",
                        "Procedure clarifies. Order holds the chamber.",
                        {"order": 2},
                    ),
                    Choice(
                        "pilot-policy",
                        "Pitch a small pilot policy",
                        "A trial run is approved. Innovation enters law carefully.",
                        {"innovation": 2},
                    ),
                ],
            )
        ],
    ),
    District(
        id="technology",
        name="Technology District",
        blurb="Labs, stacks, and prototypes that wire the nation’s nerves.",
        tone="Cool light, cable gardens, humming server breezes.",
        x=62,
        y=66,
        activities=[
            Activity(
                id="lab-bench",
                prompt="A lab bench waits for your contribution. You…",
                choices=[
                    Choice(
                        "open-source",
                        "Open-source a utility module",
                        "Others fork and improve. Innovation multiplies.",
                        {"innovation": 2, "culture": 1},
                    ),
                    Choice(
                        "harden-grid",
                        "Harden a grid endpoint",
                        "Uptime holds. Order and energy stabilize.",
                        {"order": 1, "energy": 1},
                    ),
                    Choice(
                        "demo-night",
                        "Host a public demo night",
                        "Citizens see the craft. Culture meets code.",
                        {"culture": 1, "innovation": 1},
                    ),
                ],
            )
        ],
    ),
    District(
        id="construction",
        name="Construction Zone",
        blurb="Scaffolding and plans—the city literally building itself.",
        tone="Cranes, chalk lines, dust in the morning sun-panels.",
        x=82,
        y=58,
        activities=[
            Activity(
                id="site-visit",
                prompt="The foreman asks how to spend the shift. You…",
                choices=[
                    Choice(
                        "reinforce",
                        "Reinforce a load-bearing span",
                        "Safety first. Order underpins every floor.",
                        {"order": 2, "energy": 1},
                    ),
                    Choice(
                        "new-method",
                        "Try a modular build method",
                        "The schedule shrinks. Innovation on the site.",
                        {"innovation": 2},
                    ),
                    Choice(
                        "mural-wall",
                        "Commission a mural on the fence",
                        "Passersby slow down. Culture softens the hard hat zone.",
                        {"culture": 2},
                    ),
                ],
            )
        ],
    ),
    District(
        id="tournament",
        name="Tournament District",
        blurb="Brackets, banners, and seasons that crown city champions.",
        tone="Grand stands, medal light, anthems in the air.",
        x=55,
        y=32,
        activities=[
            Activity(
                id="bracket-desk",
                prompt="The bracket desk needs a ruling. You…",
                choices=[
                    Choice(
                        "strict-seed",
                        "Enforce strict seeding rules",
                        "Fairness stands. Order keeps the season clean.",
                        {"order": 2},
                    ),
                    Choice(
                        "wildcard",
                        "Add a wildcard exhibition slot",
                        "Underdogs roar. Culture and energy spike.",
                        {"culture": 1, "energy": 2},
                    ),
                    Choice(
                        "format-tweak",
                        "Tweak the scoring format",
                        "The meta shifts. Innovation remakes the game.",
                        {"innovation": 2},
                    ),
                ],
            )
        ],
    ),
    District(
        id="airways",
        name="Technopolis Airways",
        blurb="Lifts, shuttles, and sky lanes linking every district.",
        tone="Runway glow, departure boards, wind over the platform.",
        x=88,
        y=34,
        activities=[
            Activity(
                id="gate-choice",
                prompt="A shuttle delay ripples across the hub. You…",
                choices=[
                    Choice(
                        "reroute",
                        "Reroute passengers with clarity",
                        "Queues dissolve. Order restores the sky lanes.",
                        {"order": 2, "energy": 1},
                    ),
                    Choice(
                        "comfort-lounge",
                        "Open an impromptu comfort lounge",
                        "Strangers share stories. Culture fills the wait.",
                        {"culture": 2},
                    ),
                    Choice(
                        "flight-algo",
                        "Patch the flight-sequencing algo",
                        "Departures snap back. Innovation saves the hour.",
                        {"innovation": 2, "energy": 1},
                    ),
                ],
            )
        ],
    ),
    District(
        id="entertainment",
        name="Entertainment District",
        blurb="Stages, screens, and nights that refuse to end early.",
        tone="Marquee light, bass through the pavement, laughter in lines.",
        x=30,
        y=38,
        activities=[
            Activity(
                id="show-night",
                prompt="A venue offers you the next slot. You…",
                choices=[
                    Choice(
                        "open-mic",
                        "Host an open-mic for citizens",
                        "Voices fill the room. Culture blooms loud.",
                        {"culture": 2, "energy": 1},
                    ),
                    Choice(
                        "premiere",
                        "Premiere a new short film",
                        "Screens light new worlds. Innovation in story.",
                        {"innovation": 1, "culture": 1},
                    ),
                    Choice(
                        "quiet-hours",
                        "Champion quiet hours after midnight",
                        "Neighbors rest. Order balances the nightlife.",
                        {"order": 2},
                    ),
                ],
            )
        ],
    ),
    District(
        id="media",
        name="Media District",
        blurb="Studios and signal towers that narrate the nation’s day.",
        tone="Cameras, edit bays, headlines scrolling in glass.",
        x=78,
        y=78,
        activities=[
            Activity(
                id="broadcast",
                prompt="The noon broadcast needs an angle. You…",
                choices=[
                    Choice(
                        "citizen-voices",
                        "Feature citizen voices from every district",
                        "The feed feels shared. Culture widens the lens.",
                        {"culture": 2},
                    ),
                    Choice(
                        "fact-desk",
                        "Staff a rigorous fact desk",
                        "Trust holds. Order underwrites the signal.",
                        {"order": 2},
                    ),
                    Choice(
                        "new-format",
                        "Pilot an interactive report format",
                        "Viewers choose deeper. Innovation remakes the news.",
                        {"innovation": 2, "energy": 1},
                    ),
                ],
            )
        ],
    ),
]


def get_district(district_id: str) -> Optional[District]:
    for district in DISTRICTS:
        if district.id == district_id:
            return district
    return None
