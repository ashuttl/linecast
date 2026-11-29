# Star data

`stars.bin` is the Yale Bright Star Catalogue, 5th revised edition (Hoffleit & Warren, 1991), through visual magnitude 6.5: 8,404 stars. It is built by `scripts/build_sky_catalogue.py` from http://tdc-www.harvard.edu/catalogs/bsc5.dat.gz. The existing names and cultures refer to indices in this file.

`stars-deep.bin.gz` is an adaptation of **HYG v4.1 by David Nash / Astronexus**, https://github.com/astronexus/HYG-Database, now maintained at https://codeberg.org/astronexus/hyg. HYG combines Hipparcos, Yale and Gliese data. The source and this adapted data file are licensed under **Creative Commons Attribution-ShareAlike 4.0 International**, https://creativecommons.org/licenses/by-sa/4.0/. This data licence applies to the supplement; the application code retains its own licence.

Changes made by linecast: select 108,520 stars fainter than the Yale limit, through visual magnitude 12.0; remove matches to the bundled Yale stars by HR or HD identifier; convert J2000 right ascension from hours to degrees; quantize positions to 0.001 degree, visual magnitude to 0.1 and B−V to 0.02; use neutral colour where HYG has none; retain HIP identifiers (HYG identifiers where HIP is absent); omit other fields; arrange records in spatial bins and compress. Stars whose magnitude rounds to 6.5 are omitted from the supplement. The selection is not a complete survey to magnitude 12. Individual faint stars are recorded to that depth, with coverage set by HYG's source catalogues. Positions are fixed at J2000; runtime proper motion and precession are not applied.

Rebuild with `python scripts/build_deep_stars.py --from DIR`. Put `bsc5.dat.gz` and [hygdata_v41.csv](https://raw.githubusercontent.com/astronexus/HYG-Database/main/hyg/CURRENT/hygdata_v41.csv) in that directory. The script documents the binary format; the embedded header records SHA-256 hashes of both source files. The output is deterministic. The application reads the bundled file offline, only when a magnified dark sky needs it.

# Extended objects

`sky-objects.json.gz` contains 107 Messier objects adapted from Olaf Frohn's d3-celestial `messier.json` and `dsonames.json`, https://github.com/ofrohn/d3-celestial/tree/master/data. The data is redistributed under the BSD 3-Clause licence reproduced below. The build selects positions, integrated magnitudes, angular dimensions, object types and names; converts negative RA to 0–360°; and excludes M24 (already represented in the Milky Way layer), M40 and M73 (stars/asterisms). `dsonames.json` names the objects in fourteen of linecast's languages. In the others, and for objects it leaves unnamed, the names are Wikidata labels (CC0) matched by Messier number, leaving out designations, labels that repeat the English name, and labels that are a constellation's name. Traditional Chinese uses the Chinese names written in the traditional characters. Rebuild with `python scripts/build_sky_objects.py --from DIR` after the catalogue, since the build reads the constellation names from `sky.json.gz`; the Wikidata answer is kept in DIR as `wikidata_objects.csv`.

The glows are schematic, not astrophotographs or predictions of naked-eye visibility. Andromeda's major-axis position angle, 37.7° east of celestial north, comes from [Paul Hodge's Atlas of the Andromeda Galaxy, introduction, Table 1](https://ned.ipac.caltech.edu/level5/ANDROMEDA_Atlas/Hodge_intro.html) (1981; citing de Vaucouleurs 1958). Other extended objects use circular glows of the same elliptical area because this source does not provide orientations. Open clusters keep their constituent catalogued stars, with labels and hover regions but no diffuse glow.

Copyright (c) 2015, Olaf Frohn
All rights reserved.

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

3. Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

# Swahili names

The Swahili interface retains the IAU star names and Latin constellation names except for four names used by Tanzanian astronomer Noorali T. Jiwaji. **Msalaba wa Kusini** (Crux) and **Ng’e** (Scorpius) are documented in [Namna Ya Kuelewa Nyota Za Mbinguni](https://sites.google.com/site/astronomyintanzania/astronomiakwakiswahili). **Simba** (Leo) and **Mapacha** (Gemini) are among the constellations his [Burudani Ya Sayari Angani](https://sites.google.com/site/astronomyintanzania/burudaniyasayariangani) names, and Swahili Wikipedia titles Leo and Gemini the same way. The same article names Mwindaji and Bikira, which would be Orion and Virgo, but Swahili Wikipedia calls those two Jabari and Mashuke, so both keep their Latin names until a source settles them. These are names for the existing IAU figures, not a separate sky culture. The catalogue builder keeps the four names as sourced overrides; further names need an astronomical identification and a source before inclusion.

# Welsh names

Welsh Wikipedia titles the constellations by their Latin names, as Welsh astronomy mostly writes them, and Wikidata's Welsh labels follow it. The catalogue builder keeps 26 Welsh constellation names as sourced overrides, with the source of each beside it in the script.

- Eleven are names that Welsh Wikipedia gives beside the Latin in the first sentence of the constellation's article, such as Yr Arth Fawr and Llys Dôn.
- The twelve of the zodiac are tabulated as constellations in Welsh Wikipedia's article on the zodiac, and given as the zodiac constellations in Wiktionary's Welsh entries. Six of them also appear in Welsh Wikipedia's prose about objects in those constellations.
- Y Ci Mawr, Y Ci Bach, Ercwlff, and Y Forhwch come from Welsh Wikipedia's prose and tables. Y Ci Mawr and Y Tarw also appear in the Clwydian Range and Dee Valley AONB's Welsh star guide, *Wedi'i ysgrifennu yn y sêr* (2019).

Sirius is Seren y Ci, after Welsh Wikipedia and Geiriadur Prifysgol Cymru. Capella is Yr Afr, after Welsh Wikipedia, which cites Geiriadur yr Academi. Polaris is Seren y Gogledd. The other constellations and stars keep their Latin and IAU names.

# Hebrew and Arabic names

The experimental Hebrew and Arabic interfaces use Wikidata labels (CC0) for the IAU constellations and named stars, matched by English constellation names and Henry Draper identifiers. The catalogue builder filters translated Bayer designations and retains the IAU name where a usable local name is missing. Its overrides supply Sirius from [Q3409](https://www.wikidata.org/wiki/Q3409) and Arabic Vega from [Q3427](https://www.wikidata.org/wiki/Q3427), and exclude two mismatched star labels. These names still need native-speaker review. When rebuilding from a cached source directory, refresh `wikidata_stars.csv` and `wikidata_constellations.csv` to include the new languages.
