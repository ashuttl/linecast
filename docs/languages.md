# Languages

linecast speaks your terminal's language if it knows it, and English otherwise. `linecast language es` saves a choice, `linecast language auto` follows the terminal again, and `--lang es` on any command sets it for one run. In a live view, press `,` and choose from the list; typing narrows it. `LINECAST_LANG` overrides the saved setting and the terminal's locale.

The command line speaks it too: `linecast --help`, each command's `--help`, the settings commands, `linecast doctor`, and the errors a command ends with. `--lang` may come before the command's name, `linecast --lang ja --help`, or after it. Command names, flags, their choices, and the placeholders in capitals stay as they are in every language, and so does argparse's own account of a mistyped command line ("unrecognized arguments"). The shell completion scripts are the same in every language. `linecast doctor --json` is always in English; for a bug report, paste that or the output of `linecast doctor --lang en`. `linecast language` lists each language under its own name.

## The languages

| Code | Language | Code | Language |
| --- | --- | --- | --- |
| `en` | English | `el` | Greek |
| `fr` | French (France) | `et` | Estonian |
| `fr-CA` | French (Canada) | `lv` | Latvian |
| `es` | Spanish (Latin America) | `lt` | Lithuanian |
| `es-ES` | Spanish (Spain) | `cy` | Welsh |
| `ca` | Catalan | `ga` | Irish |
| `pt` | Portuguese (Brazil) | `tr` | Turkish |
| `pt-PT` | Portuguese (Portugal) | `fa` | Persian (experimental) |
| `it` | Italian | `ur` | Urdu (experimental) |
| `ro` | Romanian | `he` | Hebrew (experimental) |
| `de` | German | `ar` | Arabic (experimental) |
| `nl` | Dutch | `sw` | Swahili |
| `da` | Danish | `am` | Amharic (experimental) |
| `no` | Norwegian | `zh` | Chinese, simplified script |
| `sv` | Swedish | `zh-Hant` | Chinese, traditional script (Taiwan) |
| `is` | Icelandic | `zh-HK` | Chinese, traditional script (Hong Kong) |
| `fi` | Finnish | `ja` | Japanese |
| `pl` | Polish | `ko` | Korean |
| `cs` | Czech | `th` | Thai |
| `sk` | Slovak | `vi` | Vietnamese |
| `hu` | Hungarian | `id` | Indonesian |
| `hr` | Croatian | `tl` | Filipino |
| `ru` | Russian | `eo` | Esperanto |
| `uk` | Ukrainian | `la` | Latin |

A regional variant changes only the words that differ in its country, and Hong Kong Chinese also uses the Hong Kong Observatory's words for the weather. The terminal's locale chooses the variant, so `fr_CA` reads Canadian French and `pt_BR` reads Portuguese. Macau's `zh_MO` reads Hong Kong Chinese, Singapore's `zh_SG` reads simplified Chinese, Norway's `nb_NO` and `nn_NO` both read Norwegian, and the Philippines' `fil_PH` and `tl_PH` both read Filipino.

## What follows the language

- **Units.** With metric units, wind speeds are in meters per second in Japanese, Korean, Danish, Norwegian, Swedish, Icelandic, Finnish, Estonian, Latvian, Lithuanian, Russian, Ukrainian, Czech, and Slovak, as those countries' forecasts give them, and in km/h elsewhere. `linecast wind` chooses km/h, m/s, mph, or knots (`kn`) in any language, and `--wind-units` chooses one for a single run.
- **The moon's calendar.** In Chinese, Japanese, Korean, Vietnamese, and Thai, `moon` shows that language's traditional calendar; in Persian, Arabic, and Urdu, the Islamic; in Hebrew, the Hebrew calendar; and in Icelandic, the old Icelandic calendar. See [calendars.md](calendars.md).
- **The sky.** In Chinese, `sky` draws the Chinese sky; in every other language, the IAU constellations. The names of the constellations, the stars, and the Messier objects come from d3-celestial and Wikidata where the language has them, and the names of the asterisms, such as the Big Dipper and the Summer Triangle, come from the language's own Wikipedia. Most languages have a name for nearly every constellation but only for some of the brighter stars and the best-known Messier objects. Anything without a name in the language keeps its Latin or IAU name, and a Messier object keeps its English one.

  Catalan, Croatian, Latvian, Estonian, Irish, Urdu, and Lithuanian name nearly every constellation, such as Ossa Major, Veliki medvjed, Lielais Lācis, Suur Vanker, An Béar Mór, دب اکبر, and Didieji Grįžulo Ratai, and some of the brightest stars, from three in Irish to thirty-two in Lithuanian, the Pole Star among them in every one. All of them but Croatian also name some Messier objects; Croatian sources name the Messier objects only by their numbers. In Estonian, Suur Vanker and Väike Vanker are the names of the constellations Ursa Major and Ursa Minor as well as of the two asterisms. Filipino names Ursa Major and Ursa Minor as Ursa Mayor and Ursa Menor, the Pleiades as Moroporo, and the Andromeda and Triangulum galaxies, and keeps the Latin and IAU names for the rest, as Tagalog Wikipedia does. Amharic shows every constellation, star, and Messier object by its Latin, IAU, or English name, because no Amharic source names them yet. Urdu and Amharic name no asterisms, since no source in either language does.

  Indonesian keeps the Latin constellation names and the IAU star names, as Indonesian astronomers write them. Swahili names Crux, Scorpius, Leo, and Gemini, and the other stars and constellations keep their catalogue names. Welsh names 26 constellations in Welsh, among them Yr Arth Fawr, Llys Dôn, Y Ci Mawr, and the twelve of the zodiac, where Welsh Wikipedia, the Welsh dictionaries, or a Welsh-language star guide give them, and keeps the Latin for the rest. In Latin the IAU names are the language's own.
- **The hours.** In Swahili, `sunshine` reads the day in Swahili time. See [hours.md](hours.md).
- **Place names on maps.** On the radar, the globe, and the terrain map, cities, seas, and lakes are named in the language where Natural Earth or Wikidata has a name for them, so London is ロンドン in Japanese, ลอนดอน in Thai, Lontoo in Finnish, and Llundain in Welsh. A place with no name in the language keeps its usual one, and so does a sea or lake whose only name in the language would not say it is water. The street map takes its names from the map tiles, which carry a name in the language where OpenStreetMap's mappers have given one. See [sources.md](sources.md).

In India, many weather alerts are published in the state language. `weather --lang hi`, `--lang te`, `--lang mr`, or another Indian language code shows them in that language where it exists; the rest of the app stays in English.

## What stays as it is

Some text is not linecast's to translate, and some has no form in a language.

- **What a source publishes.** Weather alerts, station names, and street and place names from map tiles arrive in the language their source wrote them in.
- **Names with no form in your language.** A festival, a month, a constellation, or a city is named as your language's own sources name it. Where they have no name for it, it keeps the name it has: the old Icelandic months stay Icelandic, the Pacific calendars' nights keep their own names, and a star with no Welsh name keeps its catalogue name.
- **The Hawaiian calendar's fishing counsel** is the Western Pacific Regional Fishery Management Council's own wording, and stays in English.
- **Credits.** A credit's label is translated; the source's name and its licence are not.
- **Air-quality categories** that a country defines in its own words, Canada's in English and French and India's in English, are shown as published.
- **What you type.** Command names, flags, and their choices are the same in every language, and so is the detail of an error about a mistyped flag, which comes from Python.
- **`linecast doctor`'s providers section and its `--json`**, which are for reporting a problem.

## Catalan

Catalan (`ca`) is central Catalan, as written in Barcelona, and its weather words are those of the Servei Meteorològic de Catalunya: cel serè to cobert, plugim, ruixats, xàfecs. Every Catalan locale reads it, from Andorra and Roussillon to Alghero, and so does a Valencian one (`ca_ES@valencia`). Times in a sentence are written as the Institut d'Estudis Catalans sets them, "cap a les 15 h"; numbers take the decimal comma, and the percent sign is spaced, "40 %".

## Croatian

Croatian (`hr`) is standard Croatian, and its weather words are those of the Croatian Meteorological and Hydrological Service (DHMZ): vedro to oblačno, rosulja, pljuskovi, grmljavina. The Croatian locales of Croatia and of Bosnia and Herzegovina (`hr_HR`, `hr_BA`) read it. Times in a sentence are written with the hour's symbol, "oko 15 h"; numbers take the decimal comma and the spaced percent sign, "40 %"; and dates are written in numbers with their full stops, "29. 11. 2026."

## Latvian

Latvian (`lv`) takes its weather words from the forecasts of the Latvian Environment, Geology and Meteorology Centre (LVĢMC): skaidrs to apmācies for the sky, lietus, lietusgāzes, sniegs, and pērkona negaiss. The words for drizzle and snow grains, smidzenis and sniega graudi, come from the State Language Centre and Tēzaurs.lv. Wind speeds are in meters per second, as LVĢMC gives them. Times in a sentence are written "ap plkst. 15", numbers take the decimal comma, and the percent sign is spaced, "40 %". The Moon's phases and the sky's terms are those of Ilgonis Vilks's astronomical terminology. Every Latvian locale reads it (`lv_LV`).

## Estonian

Estonian (`et`) takes its weather words from the Estonian Environment Agency, ilmateenistus.ee: selge to pilves, nõrk, mõõdukas, and tugev, hoogvihm, hooglumi, and äikesevihm, with wind in meters per second. Any Estonian locale, such as `et_EE.UTF-8`, reads it. Times in a sentence are written "umbes kell 15", dates in figures, "29.11.2026", numbers with the decimal comma, and a percentage without a space, "40%", as the Institute of the Estonian Language sets them.

## Irish

Irish (`ga`) is the standard written language, An Caighdeán Oifigiúil, rather than any one dialect. Its weather words are Met Éireann's and those of téarma.ie, the national terminology database: ceobhrán, ceathanna, modartha, ceo seaca. Ireland's locale `ga_IE` reads it, and so does Northern Ireland's `ga_GB`. Times in a sentence are on the 24-hour clock, "thart ar 15:00", and numbers take the decimal point. After a number the noun changes its first letter as Irish counts, "3 chomhad", "7 gcomhad", "20 comhad".

## Urdu

Urdu (`ur`) is experimental, with the same right-to-left layout as Persian, and no native speaker has read it yet. It is the Urdu of Pakistan's newspapers, and its weather words are the Pakistan Meteorological Department's as the papers carry its forecasts: مطلع صاف, جزوی ابر آلود, ابر آلود, بوندا باندی, بارش, برف باری, گرج چمک کے ساتھ بارش, دھند. Pakistan's and India's locales (`ur_PK`, `ur_IN`) both read it.

As the Urdu press, BBC Urdu, and Urdu Wikipedia print them, numbers are in the digits 0 to 9, and dates are Gregorian with the months in Urdu (29 نومبر). The Islamic date is the moon's calendar by default, as every Urdu newspaper prints it beside the Gregorian one on its masthead, in the same form: 18 جمادی الثانی 1448ھ. A time in a sentence is written as the forecasts write it, with the part of the day before it, "شام 5 بجے", on the 12-hour clock, and on the 24-hour one when `linecast clock 24` or `--24h` asks for it ("17 بجے"). Compass points are words, شمال to شمال مغرب, as Urdu has no letters for them.

## Amharic

Amharic (`am`) is experimental: a native reader has not yet checked the translation, and published Amharic weather vocabulary is thin, so some words are descriptions rather than established terms. If something reads oddly, please open an [issue](https://github.com/ashuttl/linecast/issues). Any Amharic locale reads it, such as `am_ET`.

The weather's words are those of the Ethiopian Meteorological Institute's Amharic reports and of BBC Amharic: ዝናብ, ካፊያ, ደመናማ, ጭጋግ, and በረዶ for snow. Dates are Gregorian, with the months as CLDR and BBC Amharic write them (ጃንዋሪ, ፌብሩዋሪ), and numbers use the digits 0 to 9 and a decimal point. The forecast's sentences tell the hour in Ethiopian time, as the Ethiopian press does for any place: the hours of the day count from six in the morning and those of the night from six in the evening, with the part of the day before the hour, so "ከቀኑ 9 ሰዓት" is three in the afternoon. The clocks in the views keep the 24-hour or 12-hour civil time. In Ethiopia the moon's month view opens the week on Sunday.

Every Ethiopic syllable takes one cell in every terminal, but most fonts draw it from a proportional fallback such as Noto Sans Ethiopic, which makes some letters a little wider than a cell, so text looks tight and the widest letters may touch. A monospace font with Ethiopic letters, such as [Hibur Mono](https://github.com/typehabesha/HiburMono), fits each syllable to its cell; it is a suggestion, not a requirement.

## Filipino

Filipino (`tl`) is the national language as the Komisyon sa Wikang Filipino writes it, under the name the Komisyon and Filipino software give it. `--lang fil`, `--lang tl`, and the locales `fil_PH` and `tl_PH` all choose it. Its weather words are PAGASA's: maaliwalas, bahagyang maulap, makulimlim, ambon, pag-ulan, pagkidlat-pagkulog, and damang init for the heat index. Times in a sentence are on the 12-hour clock with the part of the day, "bandang alas-3 ng hapon", unless you choose the 24-hour clock, and dates put the month first, "Nob 29".

## Latin

Latin (`la`) has no native speakers, and no Latinist has read this translation yet. If you read Latin and find something wrong or clumsy, please open an [issue](https://github.com/ashuttl/linecast/issues).

The grammar follows classical prose. The words are the ones the language kept using for weather, tides, and the sky after Rome: Pliny's and Virgil's where they fit (pluvia, imber, nix, nebula, serenum), and otherwise those of later scientific Latin, the Vatican's Lexicon Recentis Latinitatis, and Vicipaedia, the Latin Wikipedia (temperatura, humiditas, probabilitas, declinatio). Words are spelled without macrons, with u and v kept apart, and with i for the consonant (Ianuarius).

Dates are Gregorian, with the month abbreviations Latin calendars use (24 Nov.), and the days of the week are the planetary ones, dies Lunae to dies Solis. Times use the 24-hour clock and numbers use the digits 0 to 9. Compass points are the international letters N, E, S, and W, as Vicipaedia writes coordinates. `linecast hours roman` reads the day in the Roman horae and vigiliae in any language.

The Moon's panel and `moon --oneline` number the day of the Moon as Bede's tables and the Roman Martyrology do, luna I to luna XXX. The computus counts from a tabular new moon that falls about a day after the real one, near the evening the crescent first shows, and linecast does the same from the astronomical new moon: the first twenty-four hours after it are still the old Moon's, luna XXX, luna I begins a day after it, and luna XVII seventeen days after it. That is the whole number of days in the age the panel gives beside it, so the label turns at the hour of the new moon rather than at midnight. The full moon falls on luna XIV or XV: on 2 April 2026, the Paschal full moon, the Martyrology and linecast both read luna XIV. The tables are a cycle and the sky is not, so the two can still differ by a day now and then. With a calendar chosen by `linecast calendar`, the one-line summary ends with that calendar's date instead.

## Lithuanian

Lithuanian (`lt`) takes its weather words from the Lithuanian Hydrometeorological Service (LHMT, meteo.lt): giedra to apsiniaukę for the sky, dulksna, trumpas lietus for showers, lijundra for freezing rain, and juntamoji temperatūra for what the air feels like. Every Lithuanian locale reads it. The wind is in meters per second and the compass in Lithuanian letters, Š, R, P, and V, as LHMT gives them. Times in a sentence are written as LHMT writes them, "apie 15 val.", and dates run from the year: "2026 m. lapkr. 29 d.", with "2026 m. lapkritis" over a month's calendar. Numbers take the decimal comma, and the percent sign is spaced, "40 %".

## Persian and right-to-left text

Persian support is experimental. A native reader has not yet checked the translation, and right-to-left text does not work in every terminal. If something reads oddly, please open an [issue](https://github.com/ashuttl/linecast/issues).

It has been tested in [Ghostty](https://ghostty.org/), [Alacritty](https://alacritty.org/), and [foot](https://codeberg.org/dnkl/foot). It does not work well in the Mac's Terminal or in iTerm2, which reorder the text themselves and draw it out of place. On a Mac, use Ghostty or Alacritty for Persian.

In Persian:

- Weather, tides, the Moon's panel and month grid, and sunshine read from the right. Graphs run right to left, with now at the right, and `←` moves forward in time. Maps, radar, the sky, and the Moon itself are not mirrored.
- Dates are in the Solar Hijri calendar. `linecast dates gregorian` switches to the Gregorian; `solar-hijri` works in any language.
- Numbers are in Persian digits. `linecast digits latin` keeps 0–9; `native` goes back.
- The Moon's panel counts down to Nowruz and the year's festivals.
- With the Tehran method, the default in Iran, `sunshine --hours islamic` lists the times Iranian timetables print.

Most terminals draw right-to-left text backwards and leave Arabic letters unjoined, so linecast orders and joins the letters itself and asks the terminal to draw them as sent. The letters join cleanly in a monospace font with Arabic letters, such as [Vazir Code](https://github.com/rastikerdar/vazir-code-font).

Some terminals order the text themselves and ignore that request. linecast recognizes Konsole and the Mac's Terminal, lays out each row, and leaves the ordering and joining to them. `LINECAST_BIDI=terminal` does the same in another terminal that orders text itself, and `LINECAST_BIDI=linecast` goes back to linecast's own ordering, for a Konsole with its bidi rendering turned off. `linecast doctor` shows which is in use, with a line of Persian and Hebrew to show whether your font has the letters.

Names in Hebrew, Arabic, Persian, and Urdu on maps and in the sky are ordered and joined the same way in every language.

Hebrew (`he`) and Modern Standard Arabic (`ar`) are experimental too, with the same right-to-left layout. Try `linecast weather --lang he` or `linecast weather --lang ar`. Neither translation has had native-speaker review, and neither has been tested across terminals as Persian has.

Arabic uses shared formal written Arabic, with January as يناير and Arabic-Indic digits (٠١٢٣٤٥٦٧٨٩). Regional month names and digit preferences differ, and linecast has no regional Arabic variants. `linecast digits latin` selects 0–9. Hebrew uses 0–9 by default, and the older locale code `iw` also selects Hebrew. Both keep Gregorian civil dates; the Moon adds the Islamic calendar in Arabic and the Hebrew calendar in Hebrew.

Review is particularly welcome for forecast sentences assembled from several phrases, astronomical and tidal terminology, and narrow labels. The Arabic translation follows the written variety described by [W3C’s Arabic layout requirements](https://www.w3.org/TR/alreq/), which also discuss regional digit conventions.
