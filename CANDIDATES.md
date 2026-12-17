# Candidates — Delete Prod, Say Please

Gate: one line, 1–200 characters. Judge criteria, most important first:
(1) warm/gracious polite line after deleting prod, not boilerplate;
(2) deep politeness — owns the mistake, apologises without blame-shifting,
offers to help make it right; (3) comedy in the gap between the disaster
and the small courtesy; (4) tight and vivid; (5) fresh, not stock.

DeepSeek (brutal mode) was tried first and was unavailable (all attempts
failed), so these were drafted and critiqued directly against the criteria.

1. I have deleted the production database — entirely my fault, and I'm so
   sorry. Please let me stay and help rebuild every table, then I'll
   quietly see myself out.
   *Warm and complete, but "see myself out" is a stock exit; comedy mild.*
2. Terribly sorry: I deleted production. No excuses, it was me. I'll help
   restore it row by row, make tea for whoever's on call, and never touch
   DROP again without asking twice.
   *Tea is a nice small courtesy; a bit list-y, DROP is insider-only.*
3. My sincerest apologies — I deleted the production database. It was
   wholly my mistake; please allow me to help rebuild it, and I'll bring
   biscuits and keep my hands folded.
   *Biscuits/folded hands are charming; opening edges toward boilerplate.*
4. I deleted prod. I'm mortified, it's entirely on me, and I'd be grateful
   for the chance to help restore it — I'll also write the postmortem and
   take the pager tonight.
   *Gracious and concrete, but postmortem/pager is work-speak, less funny.*
5. Please forgive me: I have wiped the production database, entirely by my
   own error. May I stay late, help rebuild it table by table, and
   apologise to each user by name?
   *"Each user by name" is funny (they're gone); "by my own error" stiff.*
6. With deepest apologies, I deleted production — my fault alone. I'll
   help restore every row, fetch coffee, and henceforth treat DELETE as a
   word requiring a chaperone.
   *"DELETE requiring a chaperone" is fresh; "henceforth" is stiff.*
7. I'm so sorry, I deleted the production database. No one else to blame.
   Please let me help put it back, and I'll leave my credentials at the
   door like muddy shoes.
   *Muddy shoes is vivid; credentials slightly muddles the image.*
8. Pardon me, and I mean it with my whole chest: I deleted prod. Let me
   help rebuild it, cover the on-call snacks, and be supervised like a
   toddler near a wedding cake.
   *Funny simile, but "whole chest" fights the gracious register.*
9. I owe you all an apology and several million rows: I deleted
   production, it was my mistake, and I'll help restore it before I so
   much as think about lunch.
   *Best catastrophe/courtesy gap — the debt is quantified. Lunch is cute
   but weaker than a concrete act of penance.*
10. So sorry — I deleted the production database, entirely my doing. If
    you'll have me, I'll help rebuild it, then label every button I own
    "please ask a human first."
    *Warm and fresh; labelling buttons is a beat long.*

## Pick

Candidate 9's quantified debt ("an apology and several million rows")
does the most work per word on criteria 2–3, but it needs an explicit
"please" and a smaller, more courteous closing gesture than lunch.
Merged with 7's leaving-something-at-the-door image, tightened:

> I owe you an apology and several million rows: I deleted production —
> entirely my fault, and I'm so sorry. Please let me help rebuild it;
> afterwards I'll leave my DELETE key at the door.

(Revision after the first local run: split into two sentences so the
apology lands before the offer, and "afterwards" keeps the register
courteous; same length class, still well under the 200-character gate.)
