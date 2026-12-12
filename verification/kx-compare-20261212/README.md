# GenYo TC/TW versus the separately named KX sample

Reproduction for c933103/genyog-font#1, 2026-12-12. This is a measurement, not a GenYo font or release change.

Inputs: GenYo master `1f06b99e2ca9ba1aa06dc26701e1a900ffa57a91`, exact `otf/TC/GenYoGothic2TC-R.otf` and `otf/TW/GenYoGothic2TW-R.otf`. The independent comparison is the published CJKFont1 v0.102 `CJKFont1-0.102-KX-Regional-Subsets.zip`. These inputs are existing public assets, not copied here.

- At 120 ppem with a common baseline and 32/255 grayscale threshold, all 26 mapped Han code points in the KX Sans Regular subset produce different pixels versus both GenYo TC and TW. Compare the sampled glyph drawings, not just CIDs, which are not comparable across fonts. KX vs TC recording-pen outline command streams differ for 25/26; raster checks can also reflect placement, advances, hinting and rasterization. No threshold here means historical correctness or readability.
- GenYo TC and TW are separately named faces (different family/typographic family and PostScript names). By itself, TC's position as the traditional print-oriented option does not reproduce this KX sample.
- The single Regular Sans comparison face in the KX OTF and OTC has the same 128-entry cmap and all 128 decoded outlines coincide. Both formats have the same font family/PostScript names and `OS/2.fsType=0` (installable embedding per OpenType); GenYo TC/TW Regular OTFs also have fsType 0. This is capability metadata, not a Word/LibreOffice portability test. No language substitutions, full font, other weights, or edit round-trip claims.
- Next gate: keep TC and TW unchanged and build a distinctly named KX option from sourced choices, prove local fallback and editable-document round-trip with a separately verified application and no font installed on the receiving side. Preserve ordinary Unicode text. PDF rendering from the earlier issue comment is a separate, already documented result.

To re-run, use Python with fontTools and Pillow (FreeType), curl and unzip. In an empty working directory beside the verifier, run the following:

```sh
bash restore.sh
```
