# DigitalPhotographyPE — The "Pro Enough" Guide to Digital Photography

A friendly, practical, zero-gatekeeping guide to leaving Auto mode for good, seeing light clearly, mastering exposure and focus, composing with intent, developing RAW files cleanly, and diagnosing why a shot missed.

## Files in This Repository

- **[`pro-enough-digital-photography-guide.md`](pro-enough-digital-photography-guide.md)** — Full Markdown source (with 9 custom vector SVG figures, 3 Mermaid diagrams, field tables, and hands-on exercises).
- **[`pro-enough-digital-photography-guide.html`](pro-enough-digital-photography-guide.html)** — Standalone, offline, print-ready HTML handout.
- **[`pro-enough-digital-photography-guide.pdf`](pro-enough-digital-photography-guide.pdf)** — Ready-to-share Letter PDF edition.
- **[`figures/`](figures/)** — Custom SVG figures plus [`figures/make_figures.py`](figures/make_figures.py) to regenerate every figure cleanly.

## What's Inside

1. **Part 1: How Cameras Actually See (and What Gear Matters)** — Why photography is a learnable craft (90-second history from camera obscura to mirrorless & computational phones), anatomy of a digital camera (glass elements, aperture blades, mechanical vs. electronic shutter, Bayer-filtered CMOS sensor, IBIS, EVF vs. OVF), to-scale sensor sizes & crop factor, building a sane starter kit (used bodies, kit zooms vs. first fast primes, SD cards, safe lens/sensor care), and smartphones vs. dedicated cameras.
2. **Part 2: Mastering Exposure & Focus (Leaving Auto Forever)** — Stops of light & the Exposure Triangle equivalence ladder, aperture ($f$-numbers, depth of field, bokeh myths, diffraction), shutter speed (freezing action vs. panning/motion blur, reciprocal rule, IBIS/OIS), ISO & photon shot noise, shooting modes (`A`/`Av`, `S`/`Tv`, `M + Auto-ISO`, exposure compensation), metering modes & reading histograms/blinkies, and autofocus mastery (`AF-S` vs. `AF-C`, Eye-AF, Back-Button Focus, Manual Focus peaking).
3. **Part 3: Lenses, Light & Composition** — Focal length field-of-view & why distance controls perspective, seeing light (apparent source size/hardness, direction, Kelvin white balance, Golden Hour/Blue Hour/overcast/midday), natural window-light portraits & 5-in-1 reflectors (Butterfly, Loop, Rembrandt, Split patterns), bounce flash & one-light off-camera fundamentals, composition tools (figure-ground separation, rule of thirds vs. symmetry, leading lines, framing, negative space, working the scene), and five everyday genres in practice.
4. **Part 4: From RAW File to Finished Photograph** — 14-bit RAW vs. 8-bit JPEG vs. HEIF, culling & the 3-2-1 backup rule, the universal 8-step non-destructive RAW editing pipeline, choosing software (free open-source Darktable & RawTherapee, Lightroom, Capture One, Photomator, Affinity Photo, Snapseed), color spaces (`sRGB` vs. Display P3/Adobe RGB), monitor sanity, exporting, and printing.
5. **Part 5: Running Hands-On Project — One Weekend, Four Lighting Challenges** — A step-by-step 10-photo local neighborhood photo essay across four classic scenarios: Bright Midday Street & Architecture, Indoor Window-Light Portrait, Golden-Hour Landscape & Environmental Story, and Blue-Hour & Night City Scene—through final culling, cohesive RAW development, and sequencing.
6. **Part 6: Real-World Craft, Ethics & Troubleshooting** — Public vs. private photography etiquette, consent, model releases, EXIF/GPS privacy, deliberate practice drills & beating Gear Acquisition Syndrome (GAS), and a complete *"My photo didn't come out right — now what?"* symptom-to-fix playbook.
7. **Appendix A:** The "Pro Enough" Digital Photography Cheat Sheet (full-stop exposure scales, quick genre settings, Kelvin white balance table, autofocus picker, histogram diagnostics, print size vs. PPI table).
8. **Appendix B:** Generous A–Z Glossary of photography terms, optical concepts, file formats, and acronyms.
9. **Appendix C:** Where to Learn More (books, free reference sites, thoughtful YouTube channels, and open-source tools).

## Build

To regenerate the SVG figures and rebuild the standalone HTML and PDF locally:

```bash
python3 figures/make_figures.py
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-digital-photography-guide.md
```

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-digital-photography-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
