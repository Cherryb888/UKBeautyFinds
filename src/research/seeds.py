"""Seed keyword list.

Mix of broad and long-tail keywords across posters (wall art), planners
(digital/printable), and Notion templates. Long-tail keywords are where
opportunity usually lives — broad ones are mostly here as calibration for
the scorer.
"""

POSTER_KEYWORDS = [
    # Broad (high competition, calibration)
    "minimalist poster",
    "botanical print",
    "typography print",
    "abstract wall art",
    "boho wall art",
    # Home / room niches
    "kitchen wall art",
    "bar cart print",
    "bathroom wall art funny",
    "nursery wall art girl",
    "nursery wall art boy",
    "home gym poster",
    "home office print",
    # Hobbies / interests
    "book lover print",
    "coffee lover print",
    "wine poster",
    "cocktail recipe print",
    "whisky print",
    "climbing poster",
    "cycling print",
    "running poster",
    "chess print",
    "guitar chord poster",
    # Fandoms / pop culture (watch trademarks!)
    "music album poster",
    "film poster minimalist",
    "formula 1 poster",
    # Pets
    "cat lover print",
    "dog breed print",
    "custom pet portrait print",
    # Typography / quotes
    "inspirational quote print",
    "family name sign print",
    "wedding vows print",
    # Travel / places
    "london skyline print",
    "edinburgh print",
    "lake district poster",
    "cornwall print",
    "vintage travel poster uk",
]

PLANNER_KEYWORDS = [
    # Broad
    "printable planner",
    "digital planner",
    "notion planner template",
    # Life admin
    "adhd planner printable",
    "adhd daily planner",
    "weekly meal planner printable",
    "grocery list printable",
    "household binder printable",
    "cleaning schedule printable",
    "budget planner printable",
    "debt payoff tracker printable",
    # Fitness / wellness
    "fitness planner printable",
    "workout planner printable",
    "habit tracker printable",
    "self care planner",
    # Study / work
    "student planner printable",
    "revision planner gcse",
    "phd planner",
    "teacher planner printable",
    "small business planner",
    "content planner printable",
    # Life events
    "wedding planner printable",
    "baby planner printable",
    "house move checklist printable",
    "travel itinerary template",
    # Notion specific
    "notion adhd template",
    "notion second brain template",
    "notion freelancer template",
    "notion finance tracker",
    "notion wedding planner",
]

NOTION_KEYWORDS = [
    # Broad — calibration, heavily saturated
    "notion template",
    "notion planner",
    "notion dashboard",
    # Productivity systems
    "notion second brain template",
    "notion gtd template",
    "notion life os template",
    "notion weekly planner",
    "notion daily planner",
    # Neurodivergent — strong demand, often underserved
    "notion adhd planner",
    "notion adhd dashboard",
    "notion autism planner",
    # Students — UK-specific angles
    "notion student planner",
    "notion gcse revision planner",
    "notion a level planner",
    "notion university planner",
    "notion phd planner",
    # Money / career
    "notion finance tracker",
    "notion budget planner uk",
    "notion freelancer template",
    "notion small business template",
    "notion job search tracker",
    # Life / wellness
    "notion habit tracker",
    "notion fitness planner",
    "notion meal planner",
    "notion reading tracker",
    "notion wedding planner uk",
    "notion house move template",
    # Creator economy
    "notion content planner",
    "notion social media planner",
    "notion youtube planner",
    # Teachers / homeschool
    "notion teacher planner uk",
    "notion homeschool planner",
]

ALL_KEYWORDS = POSTER_KEYWORDS + PLANNER_KEYWORDS + NOTION_KEYWORDS
