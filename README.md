# Seriously Upgraded Fried Rice

A complete fried rice recipe for the make.fun text program "The Seriously Upgraded Fried Rice Recipe".

## Entry

`main.py` writes the recipe to `/output/entry.txt`. The recipe lists exact amounts for the sauce (soy, oyster, sesame, sugar), protein (chicken thigh), vegetables (carrot, peas), eggs and aromatics (garlic, spring onions), then runs the wok in timed steps: chicken 3 min, garlic 30 sec, carrot and peas 2 min, eggs 1 min, rice pressed flat and fried 3 min without stirring for smoky edges, sauce tossed 2 min.

Two variations (prawns swap, chilli crisp for heat) and three tips (day-old rice, smoking wok before the oil, no stirring for the first three minutes) guard the one failure mode: wet rice steaming instead of frying.

## Run

```
python3 main.py
```

Writes the entry to `/output/entry.txt`. The entry is inside the 1–1000 character gate.
