// The terminal's colours, and every ink drawn from them: terminal/theme.py,
// sunshine/palette.py, sky/palette.py, moon/palette.py and weather/style.py.
// A theme is a background, a foreground and the sixteen ANSI slots. Colours
// are [r, g, b], 0 to 255.

const hex = (s) => [0, 2, 4].map((i) => parseInt(s.slice(i, i + 2), 16));
const list = (s) => s.trim().split(/\s+/).map(hex);

// The Minitel had eight greys, one for each of videotex's colours.
const minitel = "000000 7f7f7f b2b2b2 e5e5e5 666666 999999 cccccc ffffff";

export const THEMES = {
  "Tokyo Night": "1a1b26 a9b1d6 32344a f7768e 9ece6a e0af68 7aa2f7 ad8ee6 449dab 787c99 444b6a ff7a93 b9f27c ff9e64 7da6ff bb9af7 0db9d7 acb0d0",
  "Catppuccin": "1e1e2e cdd6f4 45475a f38ba8 a6e3a1 f9e2af 89b4fa f5c2e7 94e2d5 bac2de 585b70 f38ba8 a6e3a1 f9e2af 89b4fa f5c2e7 94e2d5 a6adc8",
  "Everforest": "2d353b d3c6aa 475258 e67e80 a7c080 dbbc7f 7fbbb3 d699b6 83c092 d3c6aa 475258 e67e80 a7c080 dbbc7f 7fbbb3 d699b6 83c092 d3c6aa",
  "Gruvbox": "282828 d4be98 3c3836 ea6962 a9b665 d8a657 7daea3 d3869b 89b482 d4be98 3c3836 ea6962 a9b665 d8a657 7daea3 d3869b 89b482 d4be98",
  "Kanagawa": "1f1f28 dcd7ba 090618 c34043 76946a c0a36e 7e9cd8 957fb8 6a9589 c8c093 727169 e82424 98bb6c e6c384 7fb4ca 938aa9 7aa89f dcd7ba",
  "Matte Black": "121212 bebebe 333333 d35f5f ffc107 b91c1c e68e0d d35f5f bebebe bebebe 8a8a8d b91c1c ffc107 b90a0a f59e0b b91c1c eaeaea ffffff",
  "Nord": "2e3440 d8dee9 3b4252 bf616a a3be8c ebcb8b 81a1c1 b48ead 88c0d0 e5e9f0 4c566a bf616a a3be8c ebcb8b 81a1c1 b48ead 8fbcbb eceff4",
  "Osaka Jade": "111c18 c1c497 23372b ff5345 549e6a 459451 509475 d2689c 2dd5b7 f6f5dd 53685b db9f9c 63b07a e5c736 acd4cf 75bbb3 8cd3cb 9eebb3",
  "Ristretto": "2c2525 e6d9db 72696a fd6883 adda78 f9cc6c f38d70 a8a9eb 85dacc e6d9db 948a8b ff8297 c8e292 fcd675 f8a788 bebffd 9bf1e1 f1e5e7",
  "Rosé Pine": "191724 e0def4 26233a eb6f92 31748f f6c177 9ccfd8 c4a7e7 ebbcba e0def4 6e6a86 eb6f92 31748f f6c177 9ccfd8 c4a7e7 ebbcba e0def4",
  "Minitel": `060606 d8d8d8 ${minitel} ${minitel}`,
  "Catppuccin Latte": "eff1f5 4c4f69 bcc0cc d20f39 40a02b df8e1d 1e66f5 ea76cb 179299 5c5f77 acb0be d20f39 40a02b df8e1d 1e66f5 ea76cb 179299 6c6f85",
  "Rosé Pine Dawn": "faf4ed 575279 f2e9e1 b4637a 286983 ea9d34 56949f 907aa9 d7827e 575279 9893a5 b4637a 286983 ea9d34 56949f 907aa9 d7827e 575279",
};

const { round, max, min, abs, sqrt } = Math;
const ch = (v) => max(0, min(255, v));
// Python rounds halves to even; the inks are held to its bytes
const even = (v) => { const r = round(v); return abs(v % 1) === 0.5 && r % 2 ? r - 1 : r; };
export const lerp = (a, b, t) => { t = !(t < 1) ? 1 : t < 0 ? 0 : t; return a.map((v, i) => ch(even(v + (b[i] - v) * t))); };
export const mix = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t);
const lin = (c) => { const x = max(0, min(1, c / 255)); return x <= 0.04045 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4; };
export const lum = ([r, g, b]) => 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b);
export const contrast = (a, b) => { const x = lum(a), y = lum(b); return (max(x, y) + 0.05) / (min(x, y) + 0.05); };
export const lighten = (c, t) => lerp(c, [255, 255, 255], t);
export const darken = (c, t) => lerp(c, [0, 0, 0], t);
export const css = (c, a = 1) => `rgb(${round(c[0])} ${round(c[1])} ${round(c[2])}${a < 1 ? ` / ${a}` : ""})`;

export function stops(table, x) {
  if (x <= table[0][0]) return table[0][1];
  for (let i = 1; i < table.length; i++) if (x <= table[i][0]) {
    const [a, c] = table[i - 1], [b, d] = table[i];
    return mix(c, d, (x - a) / (b - a));
  }
  return table[table.length - 1][1];
}

function hls([r, g, b]) {
  r /= 255; g /= 255; b /= 255;
  const M = max(r, g, b), m = min(r, g, b), l = (M + m) / 2, d = M - m;
  if (!d) return [0, l, 0];
  const s = l <= 0.5 ? d / (M + m) : d / (2 - M - m);
  const rc = (M - r) / d, gc = (M - g) / d, bc = (M - b) / d;
  const h = r === M ? bc - gc : g === M ? 2 + rc - bc : 4 + gc - rc;
  return [(((h / 6) % 1) + 1) % 1, l, s];
}
function rgb(h, l, s) {
  if (!s) return [l * 255, l * 255, l * 255];
  const b = l <= 0.5 ? l * (1 + s) : l + s - l * s, a = 2 * l - b;
  const v = (x) => { x = ((x % 1) + 1) % 1; return x < 1 / 6 ? a + (b - a) * x * 6 : x < 0.5 ? b : x < 2 / 3 ? a + (b - a) * (2 / 3 - x) * 6 : a; };
  return [v(h + 1 / 3) * 255, v(h) * 255, v(h - 1 / 3) * 255];
}

export function makeInks(name) {
  const [bg, fg, ...ansi] = list(THEMES[name]);
  const light = lum(bg) > 0.5, white = [250, 252, 255];
  const ensure = (c, over = bg, least = 2) => {
    if (contrast(c, over) >= least) return c;
    const pole = lum(over) > 0.5 ? [0, 0, 0] : [255, 255, 255];
    for (let i = 1; i < 11; i++) { const x = lerp(c, pole, i / 10); if (contrast(x, over) >= least) return x; }
    return pole;
  };
  const best = (cs, least = 2, over = bg) => ensure(cs.reduce((a, c) => contrast(c, over) > contrast(a, over) ? c : a), over, least);
  const neutral = (v) => (light ? lerp(fg, bg, v) : lerp(bg, fg, v));
  const surface = (v) => lerp(bg, fg, v);
  const hueGap = (c, at) => abs(((hls(c)[0] * 360 - at + 540) % 360) - 180);
  const clampHue = (c, at, within) => {
    const [h, l, s] = hls(c), d = ((h * 360 - at + 540) % 360) - 180;
    if (abs(d) <= within) return c;
    return rgb((((at + max(-within, min(within, d))) % 360 + 360) % 360) / 360, l, s).map((v) => ch(even(v)));
  };
  const deepen = (c, by, least) => {
    for (let s = round(by * 100); s >= 0; s--) { const x = darken(c, s / 100); if (contrast(x, bg) >= least) return x; }
    return ensure(c, bg, least);
  };

  // re-ink a calibrated colour in the theme's own hues (theme.themed)
  const anchors = [1, 3, 2, 6, 4, 5].map((i) => { const [h, , s] = hls(ansi[i]); return [h, s]; });
  const themed = (c) => {
    const [h, l, s] = hls(c);
    if (s <= 0.001 || l <= 0 || l >= 1) return c;
    const x = (h * 6) % 6, i = Math.floor(x), t = x - i, [h0, s0] = anchors[i], [h1, s1] = anchors[(i + 1) % 6];
    const d = ((h1 - h0 + 1.5) % 1) - 0.5;
    let o = rgb(h0 + d * t, l, min(1, s * sqrt(s0 + (s1 - s0) * t))).map((v) => ch(even(v)));
    const want = lum(c), y = lum(o);
    if (abs(y - want) < 0.001) return o;
    const up = y < want, pole = up ? [255, 255, 255] : [0, 0, 0];
    let a = 0, b = 1;
    for (let k = 0; k < 14; k++) { const m = (a + b) / 2; if (lum(lerp(o, pole, m)) < want === up) a = m; else b = m; }
    return lerp(o, pole, (a + b) / 2);
  };

  const I = { name, bg, fg, ansi, light, ensure, themed, neutral, surface };
  // --- sunshine
  let night = bg;
  const blue = best([ansi[4], ansi[12], ansi[6]], 1.8), cyan = best([ansi[6], ansi[14], fg], 1.8);
  const magenta = best([ansi[5], ansi[13]], 1.8), red = best([ansi[1], ansi[9]], 1.8);
  const yellow = best([ansi[3], ansi[11]], 1.8);
  let pale = best([ansi[15], fg], 2);
  if (light) { night = darken(blue, 0.8); pale = white; }
  I.night = night;
  I.horizon = ensure(neutral(0.45), night, 1.7);
  I.curve = ensure(neutral(0.74), night, 2.4);
  I.sunGlow = [255, 214, 120];
  I.sunGlowDusk = ensure(lerp(blue, pale, 0.45), night, 1.6);
  I.amber = ensure(yellow, bg, 2.3);
  I.purple = ensure(magenta, bg, 2.3);
  I.muted = ensure(neutral(0.48), bg, 2.4);
  I.dim = ensure(neutral(0.32), bg, 2);
  I.text = ensure(fg, bg, 4.5);
  I.near = [[-18, night], [-12, darken(lerp(night, magenta, 0.18), 0.1)], [-6, lerp(night, red, 0.35)],
    [-3, lerp(red, magenta, 0.2)], [0, lerp(yellow, red, 0.28)], [3, lerp(yellow, pale, 0.2)],
    [8, lerp(yellow, cyan, 0.35)], [15, lerp(cyan, pale, 0.55)], [30, lerp(cyan, pale, 0.72)], [90, lerp(cyan, pale, 0.82)]];
  I.far = [[-18, night], [-12, darken(lerp(night, magenta, 0.14), 0.12)], [-6, lerp(night, magenta, 0.3)],
    [-3, lerp(magenta, red, 0.3)], [0, lerp(red, magenta, 0.3)], [3, lerp(red, cyan, 0.25)],
    [8, lerp(magenta, cyan, 0.4)], [15, lerp(blue, pale, 0.52)], [30, lerp(blue, pale, 0.7)], [90, lerp(blue, pale, 0.8)]];
  I.zenith = [[-18, night], [-12, darken(lerp(night, blue, 0.1), 0.14)], [-6, darken(lerp(night, blue, 0.18), 0.08)],
    [-3, lerp(night, magenta, 0.22)], [0, lerp(magenta, blue, 0.32)], [3, lerp(magenta, blue, 0.48)],
    [8, lerp(blue, cyan, 0.22)], [15, lerp(blue, cyan, 0.45)], [30, lerp(blue, pale, 0.48)], [90, lerp(blue, pale, 0.62)]];
  {
    const sky = best([ansi[4], ansi[12]], 1.8);
    const nite = light ? night : lerp(bg, sky, 0.1), day = light ? lerp(sky, pale, 0.5) : lerp(sky, pale, 0.18);
    const slate = lerp(nite, sky, 0.4), rose = lerp(lerp(magenta, red, 0.3), slate, 0.25);
    const peach = lerp(lerp(yellow, red, 0.3), pale, 0.35), haze = lerp(day, pale, 0.22);
    I.dial = [[-18, nite], [-12, lerp(nite, sky, 0.17)], [-8, slate], [-5, lerp(slate, magenta, 0.35)], [-2, rose],
      [0, lerp(rose, peach, 0.55)], [2, peach], [5, lerp(peach, haze, 0.45)], [8, lerp(peach, haze, 0.8)], [12, haze],
      [22, lerp(haze, day, 0.65)], [35, lerp(day, sky, 0.4)], [90, lerp(day, sky, 0.6)]];
  }
  // --- the sky and the Moon
  if (light) {
    I.starBright = lerp(night, white, 0.85); I.star = lerp(night, white, 0.6); I.starDim = lerp(night, white, 0.38);
    I.moonLit = white; I.moonGlow = lerp(night, white, 0.55);
    I.moonSky = darken(best([ansi[4], ansi[12]], 1.8), 0.8);
  } else {
    I.starBright = ensure(neutral(0.8), night, 3.2); I.star = ensure(neutral(0.58), night, 2.2);
    I.starDim = ensure(neutral(0.4), night, 1.5);
    I.moonLit = best([ansi[15], fg], 2.5); I.moonGlow = ensure(neutral(0.6), night, 1.8);
    I.moonSky = bg;
  }
  I.haze = lerp(night, I.starDim, 0.55);
  I.ground = darken(night, 0.45);
  I.milky = lerp(I.star, [200, 215, 255], 0.25);
  I.skyText = ensure(I.text, night, 4.5);
  I.skyDim = ensure(I.dim, night, 2);
  I.skyMuted = ensure(I.muted, night, 2.5);
  I.skyAmber = ensure(I.amber, night, 2.3);
  I.skyPurple = ensure(I.purple, night, 2.3);
  I.label = ensure(neutral(0.62), night, 2.4);
  I.figureName = lerp(night, I.label, 0.62);
  I.moonNight = darken(I.moonSky, 0.5);
  // --- the chips, the now line
  I.chip = darken(surface(0.1), light ? 0.1 : 0.45);
  I.chipText = ensure(fg, I.chip, 4.5);
  I.chipDim = ensure(surface(0.55), I.chip, 4.5);
  I.pill = surface(0.08);
  I.pillText = ensure(I.text, I.pill, 4.5);
  I.now = ensure(lerp(best([ansi[4], ansi[12]], 2), bg, 0.3), bg, 1.8);
  I.hover = ensure(surface(0.4), bg, 1.5);
  // --- the weather
  const B = best([ansi[4], ansi[12]], 2.1), Cy = best([ansi[6], ansi[14]], 2.1), G = best([ansi[2], ansi[10]], 2.1);
  const Y = best([ansi[3], ansi[11]], 2.1), Rd = best([ansi[1], ansi[9]], 2.1), M = best([ansi[5], ansi[13]], 2.1);
  Object.assign(I, { blue: B, cyan: Cy, green: G, yellow: Y, red: Rd, magenta: M });
  const deep = [ansi[4], ansi[12], darken(B, 0.2)].reduce((a, c) => (lum(c) < lum(a) ? c : a));
  const iceBlue = clampHue(hueGap(ansi[4], 215) <= hueGap(ansi[12], 215) ? ansi[4] : ansi[12], 215, 20);
  const ice = light ? darken(iceBlue, 0.55) : lighten(iceBlue, 0.6), crimson = clampHue(Rd, 340, 8);
  I.temp = [[-40, ensure(ice, bg, 2.1)], [15, ensure(deep, bg, 2.1)], [32, B], [45, Cy], [55, G],
    [65, ensure(lerp(G, Y, 0.45), bg, 2.1)], [72, Y], [82, ensure(lerp(Y, Rd, 0.45), bg, 2.1)], [95, Rd],
    [105, deepen(crimson, 0.15, 2.1)], [115, deepen(crimson, 0.45, 2.1)]];
  I.snow = best([ansi[15], ansi[8]], 2.8);
  I.cloud = ensure(neutral(0.9), bg, 4);
  I.chartNight = light ? darken(lerp(bg, B, 0.06), 0.12) : darken(lerp(bg, B, 0.12), 0.08);
  I.chartDay = light ? lighten(lerp(bg, Cy, 0.03), 0.03) : lighten(lerp(bg, Cy, 0.06), 0.05);
  I.sunrise = ensure(lerp(Y, Rd, 0.2), bg, 2);
  I.sunset = ensure(lerp(Rd, M, 0.25), bg, 2);
  // --- the map (maps/globe_now.py, maps/paint.py, radar/palettes.py)
  I.mapNight = themed([41, 51, 77]);
  I.cloudDay = themed([236, 240, 244]);
  I.cloudNight = themed([96, 106, 126]);
  I.cityLight = themed([255, 186, 110]);
  I.coast = light ? neutral(0.4) : ensure(neutral(0.42), bg, 2);
  I.radarSea = light ? lerp(bg, B, 0.2) : lerp(bg, B, 0.16);
  I.dusk = (light ? [[10, [205, 215, 240]], [20, [160, 150, 225]], [28, [150, 80, 200]], [35, [210, 60, 130]],
    [40, [235, 90, 60]], [48, [220, 150, 0]], [58, [90, 40, 0]]] : [[10, [0, 94, 182]], [20, [0, 94, 182]],
    [25, [36, 88, 175]], [30, [142, 75, 155]], [35, [252, 83, 112]], [40, [255, 183, 110]], [45, [255, 253, 5]],
    [52, [255, 253, 5]], [62, [255, 255, 225]]]).map(([d, c]) => [d, themed(c)]);
  I.duskSnow = (light ? [[10, [200, 225, 235]], [28, [90, 170, 200]], [42, [20, 90, 140]], [58, [10, 40, 80]]]
    : [[10, [40, 70, 110]], [28, [90, 170, 200]], [42, [180, 230, 240]], [58, [240, 255, 255]]]).map(([d, c]) => [d, themed(c)]);
  return I;
}
