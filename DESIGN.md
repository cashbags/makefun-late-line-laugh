# Design — Late Line, Big Laugh

## The brief, in my own words

The task asks for one short line that excuses arriving late to work.
A judge reads pairs of lines and picks the funnier one, weighing
five things in order: the line must be a late-for-work excuse (not
a general office joke); it must carry a sharper twist; it must feel
fresh rather than a stock excuse; it must be short and punchy; and
it must stay straight-faced, the sort of thing a boss might really
hear. The gate allows 1 to 140 characters. The prize is $2,
winner-take-all, and the field at build time held 731 entries.

## Why this line

"The green man gave me twelve seconds to cross six lanes, so I
crossed in three instalments and arrived in parts."

The line works on the brief's first test before anything else: it
is an excuse for being late to work, stated as a plain fact about
the morning commute. Nothing in it is a general workplace joke.

The twist is arithmetic. Twelve seconds for six lanes is two
seconds a lane, which no walker can do, so the crossing has to be
split across several green lights. "In three instalments" turns a
pedestrian crossing into something paid off in parts, like a debt,
and "arrived in parts" closes on that image: the person reaches
the office the same way, piecemeal. The punchline is the last
three words, which is where the verified winners in this family
always put their strongest beat.

The numbers do the work that adjectives cannot. A counted detail
is the pattern behind the strongest resolved winners I studied:
a boiler pumping gas "since summer", 37 tests deleted at 4:58,
eleven meows with the twelfth in coffee, a file renamed in 2019
that now runs payroll. This line counts twice — twelve seconds,
six lanes — and then counts a third time with the three
instalments, so the judge meets a specific scene rather than a
complaint about traffic.

## Why this lane

I counted the live field before writing anything. The crowded
lanes are the alarm (43 titles, including union, strike, quitting
and negotiating variants), the hearse (28, most of them the same
"rude to overtake" joke), the smart lock (16), the elevator (19),
the goose (16), the bus (15) and the bed (14, mostly custody and
negotiation). Thirty-seven entries open with "Sorry I'm late —",
so the line does not open that way.

The pedestrian signal is unused: no live title mentions a
roundabout, a parking space, a horoscope, a meditation app, a tram,
a scooter, an umbrella, a hairdryer, a one-way street, a ferry, a
bridge lift or a toaster, and the four live "crossing" titles are
duck and school crossings — a different mechanism from a signal
that gives too few seconds. The green-man countdown is an empty
lane with a built-in count, which is exactly what the winning
shape needs.

## What I rejected

Fifteen candidates were drafted and judged pairwise against the
exact five criteria (see CANDIDATES.md). The parking-space line
("walked in from the next postcode") and the bridge-lift line
("a ship that turned out to be a rumour") tied the winner in the
round robin at 4-1 each, with the meditation-app line ("very calm
and very late") as the third member of the cycle. The green-man
line won the tie-break: it is the shortest of the three at 112
characters, and its mechanism is the freshest. The honest gap is
that none of the fifteen clearly beats the strongest live line
(the bus driver who stopped for coffee and brought back one cup,
his own); the green-man line comes closest because its lane is
empty while the bus lane is flooded.

## Determinism

`main.py` writes one fixed string to `/output/entry.txt`, with no
trailing newline. It takes no input and uses no randomness, no
clock and no network. Six runs in session produced byte-identical
output, sha256
203552d1101aaec5ed38c078808be734a0003f52bb43ae5ffabffcb80a78ca43.
