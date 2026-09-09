Screenshot pipeline for the user guide images in ../ and ../full/.

Input:  phone captures at 1080x2316, one directory, one file per scroll page.
Output: ../<screen>[-N].jpg  topic crops (720 px) used inline in the guide
        ../full/<screen>.jpg whole-screen stitches used in <details> blocks

  python3 stitch.py        # reads manifest.json, writes out/*.png

manifest.json lists, per screen, the capture files in top-to-bottom order.
Two escape hatches per screen:

  "manual": {"1": true}    join pair 1 at the nav bar instead of matching —
                           for pairs whose only overlap is a sliver hidden
                           under the translucent navigation bar
  "joins":  {"0": 1183}    pin pair 0's scroll delta in pixels — for screens
                           that are mostly chart background, where the strip
                           matcher has no unique minimum (consumption-stats)

Measure a delta by probing several strips of page B against page A and
taking the offset they agree on; see the git history of this commit.

--------------------------------------------------------------------
2026-09-09 capture set (Sparkilo 6.0.5): stitch-2026-09-09.py

  python3 stitch-2026-09-09.py [manifest-2026-09-09.json]

Same job, three differences forced by this batch:

1. Two status-bar geometries in one set (a black 162 px bar, and a green
   bar that merges into the app bar). Every band is measured per image
   now, not taken from a CONTENT_TOP constant.
2. The matcher scores the WHOLE overlap for each candidate scroll delta
   instead of searching for one strip. One strip is what silently
   swallowed a page in trips-tab, vehicle-edit and calibration: a card
   edge or a run of identical list rows scores better high up the page
   than at the true offset, and the loss is invisible in the output
   dimensions. Two guards go with it: the a-side of the search runs to
   the full image height, because the overlap of a nearly-full-screen
   scroll lives UNDER the translucent nav bar; and the score is a mean
   over the best 75 % of rows, because a floating FAB or an "Add fill-up"
   pill corrupts a minority of rows completely and a plain mean lets
   them outvote hundreds of rows of matching text.
3. Above `NO_OVERLAP` the pages are taken not to overlap and are joined
   at the nav bar — the honest answer when a capture pair has a gap.

Manifest entries gained three keys:

  "crops":  {"<image name>": "<page file>"}   which page becomes which
            guide image; {"page":…, "rect":[y0,y1]} for an Ausschnitt
            of one card (vehicle-edit-5 is the calibration-mode card)
  "cuts":   {"0": 1985}    cut page 0 here instead of matching — used to
            drop a sticky Save bar before a butt-join
  "joins":  {"1": 950}     pin pair 1's scroll delta, for a pair whose
            overlap is only its first few lines because the capture in
            between expanded a card (calibration's Advanced section)

Verify every run on a contact sheet AND by viewing each full stitch at
full height. Both of this batch's stitching bugs were caught by eye and
neither was visible in the numbers.
