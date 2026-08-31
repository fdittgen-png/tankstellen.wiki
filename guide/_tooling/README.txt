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
