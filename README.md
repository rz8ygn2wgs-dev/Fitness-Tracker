# The Long Game Fitness

A training and food tracker that runs in the browser and installs to a phone's home screen.
Five tabs: Today, Eat (Week, My plans, Recipes, Shop), Train, Progress and More.
It has a recipe book, a weekly meal planner with a store-sorted shopping list,
ready-made programs and a program builder.

Everything a person logs stays on their own device. Nothing is sent to GitHub.
Nutrition values come from the Australian Food Composition Database (AFCD), Food Standards
Australia New Zealand, used under the FSANZ data licence (CC BY-SA 3.0 AU).
Cardio energy uses MET values from the 2024 Adult Compendium of Physical Activities.

## How the files fit together

- `src/app.html` is the one source file. Edit this, never the built files.
- `python3 build.py` writes two builds from it:
  - `index.html`: the customer build at the main link (no owner mode, no Apple Health import,
    neutral recipe wording).
  - `adam/index.html`: the owner's build at `/adam/`.
- `sw.js` keeps both working offline. Bump `CACHE` with each release.

## Releases

The version shows at the bottom of More, with a Check for updates button. Latest: 14 Dec 2026 (2): Edit program has tap-to-add exercises and a drag handle to reorder, and Swap and Build me a program no longer double up an exercise.
