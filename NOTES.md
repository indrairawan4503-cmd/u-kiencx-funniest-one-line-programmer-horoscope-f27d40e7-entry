# NOTES — Variant B: FRIDAY DEPLOY (chosen submission variant)

Concept anchor: a horoscope for a programmer whose stars align for a
Friday-afternoon deploy. Second person, forecast voice, sounds like a real
horoscope until the last few words; the turn lands late. Real dev life:
deploys, merge freezes, rollback. Banned stock material avoided throughout
(no "works on my machine", no 404, no coffee, no "turning it off and on").

## Iterations (one concept, v1–v8)

- v1 (134): "The stars align for a Friday deploy: your code is clean, your tests are green, and the universe has booked your rollback for 4:59 p.m."
  Solid skeleton, but "your code is clean, your tests are green" is two generic beats; the horoscope voice is thin and it is 25 chars short of the budget.
- v2 (145): "Mercury leaves retrograde just as you ship on Friday afternoon: the stars promise a smooth deploy, a quiet weekend, and one rollback at 4:59 p.m."
  Real horoscope opening (Mercury retrograde), second person, forecast voice; the triple promise builds and the rollback lands in the last clause. SHIPPED (see revision below).
- v3 (136): "Friday's stars favour the bold: your deploy sails through review, the build stays green, and production waits until 4:59 p.m. to object."
  "Production waits ... to object" is a good sting, but "favour the bold" is a worn horoscope cliché and the turn is telegraphed by "waits".
- v4 (128): "The planets align for your Friday deploy: every test passes, every reviewer approves, and the rollback window opens at 4:59 p.m."
  Too list-like; "rollback window opens" is jargon-y and the joke is stated rather than landed.
- v5 (151): "Your Friday horoscope says deploy with confidence: the stars are aligned, the build is green, and the merge freeze lifts just in time for the rollback."
  Uses the full budget, but "says deploy with confidence" labels the horoscope instead of being one, and the ending is muddled (a freeze lifting is good news, not the sting).
- v6 (134): "Venus enters your house of deploys this Friday: expect green builds, kind reviewers, and a production incident scheduled for 4:59 p.m."
  "House of deploys" is a nice horoscope frame, but "production incident" is flat corporate wording; less funny than "rollback".
- v7 (144): "The stars say Friday is your day to ship: your code is ready, your reviewers are kind, and the rollback gods have pencilled you in for 4:59 p.m."
  Strong runner-up: "rollback gods have pencilled you in" is funny, but "the stars say" is weaker than Mercury retrograde as a horoscope opener, and "gods" edges toward a labelled joke.
- v8 (140): "Friday's forecast is clear skies for your deploy: green builds all morning, a kind code review, and one small rollback arriving at 4:59 p.m."
  Clean, but "clear skies" + "arriving" is weather-report voice, not horoscope voice; the turn is softer than v2's.

## Pick

v2 wins: strongest horoscope voice (Mercury retrograde is a genuine
star-sign trope, not a stock programmer joke), second person throughout,
forecast about the days ahead, one concrete scene (Friday-afternoon ship),
one late turn (the rollback at 4:59 p.m. — the exact minute every dev
dreads), no banned material, 145 chars inside the 140–159 target band.

## Self-check revision (after first validation run)

v2 as first written ends "...and one rollback at 4:59 p.m." — the punch is
there, but "at" leaves the rollback sounding accidental. Revised to
"...and one rollback, scheduled for 4:59 p.m." — "scheduled" adds the
bureaucratic sting (the disaster was on the calendar all along) and uses
14 more chars of the budget (157 total). Final line:

"Mercury leaves retrograde just as you ship on Friday afternoon: the stars promise a smooth deploy, a quiet weekend, and one rollback, scheduled for 4:59 p.m."

## Validation

- Two runs of main.py: byte-identical /output/entry.txt.
- Read-only repo run: exit 0.
- Length: 1–159 chars (gate), target band 140–159.

## Why this variant won over A and C (coordinator pick)

- A (on-call, 150): "lucky hours 3 to 4 a.m." is a great sting, but "the fix is already live, untested" is slightly less surprising than a scheduled rollback.
- C (code review, 144): nitpick-vs-real-bug is a true sting but the most familiar observation of the three; loses on freshness (brief criterion 3).
- B wins on criterion 2 (sharpest late turn), criterion 3 (freshest — a rollback on the calendar), and criterion 4 (reads most like a real horoscope until the final clause).
