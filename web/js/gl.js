// The picture's three layers. Fields (the sky, the ground, the Moon) are
// shaded at the screen's own resolution, then averaged into blocks; lines are
// drawn at two dots to a block and stamped as dots; text and curves go on a
// 2D canvas over both. A block of one pixel is the fine picture; a block of
// eight, half of an 8×16 cell, is the terminal's.

export const gl = document.getElementById("gl").getContext("webgl2",
  { antialias: false, alpha: false, preserveDrawingBuffer: false, powerPreference: "high-performance" });
if (!gl) { document.getElementById("sorry").hidden = false; throw new Error("linecast: no WebGL 2"); }

const TRI = `#version 300 es
void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(p*2.-1.,0,1);}`;
const HEAD = `#version 300 es
precision highp float;precision highp int;precision highp sampler2DArray;precision highp sampler3D;
out vec4 o;uniform vec4 uRect;uniform float uH;uniform float uDpr;
const float PI=3.14159265359;
vec2 at(){return vec2(gl_FragCoord.x-uRect.x,uH-gl_FragCoord.y-uRect.y);}
`;

function compile(type, src) {
  const s = gl.createShader(type);
  gl.shaderSource(s, src);
  gl.compileShader(s);
  if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s) + "\n" + src.split("\n").map((l, i) => `${i + 1}: ${l}`).join("\n"));
  return s;
}
export class Program {
  constructor(fs, vs = TRI, head = true) {
    const p = (this.p = gl.createProgram());
    gl.attachShader(p, compile(gl.VERTEX_SHADER, vs));
    gl.attachShader(p, compile(gl.FRAGMENT_SHADER, head ? HEAD + fs : fs));
    gl.linkProgram(p);
    if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
    this.u = {};
    for (let i = 0, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i < n; i++) {
      const { name, type, size } = gl.getActiveUniform(p, i);
      this.u[name.replace("[0]", "")] = { at: gl.getUniformLocation(p, name), type, size };
    }
  }
  use(values) {
    gl.useProgram(this.p);
    let unit = 0;
    for (const k in this.u) {
      const { at, type, size } = this.u[k], v = values[k] ?? shared[k];
      if (v === undefined) continue;
      switch (type) {
        case gl.FLOAT: size > 1 ? gl.uniform1fv(at, v) : gl.uniform1f(at, v); break;
        case gl.FLOAT_VEC2: gl.uniform2fv(at, v); break;
        case gl.FLOAT_VEC3: gl.uniform3fv(at, v); break;
        case gl.FLOAT_VEC4: gl.uniform4fv(at, v); break;
        case gl.FLOAT_MAT3: gl.uniformMatrix3fv(at, true, v); break;
        case gl.INT: case gl.BOOL: gl.uniform1i(at, v); break;
        default: { // a sampler
          gl.activeTexture(gl.TEXTURE0 + unit);
          gl.bindTexture(v.target, v.tex);
          gl.uniform1i(at, unit++);
        }
      }
    }
    return this;
  }
}
const shared = {};
/** Inks for a shader: 0 to 1. */
export const c3 = (c) => [c[0] / 255, c[1] / 255, c[2] / 255];

// --- textures ---------------------------------------------------------------
function wrapFor(target, { mip, nearest, repeat }) {
  gl.texParameteri(target, gl.TEXTURE_MIN_FILTER, nearest ? gl.NEAREST : mip ? gl.LINEAR_MIPMAP_LINEAR : gl.LINEAR);
  gl.texParameteri(target, gl.TEXTURE_MAG_FILTER, nearest ? gl.NEAREST : gl.LINEAR);
  gl.texParameteri(target, gl.TEXTURE_WRAP_S, repeat ? gl.REPEAT : gl.CLAMP_TO_EDGE);
  gl.texParameteri(target, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
}
export function texture(opts = {}) {
  const t = { target: opts.array ? gl.TEXTURE_2D_ARRAY : opts.cube ? gl.TEXTURE_3D : gl.TEXTURE_2D, tex: gl.createTexture(), ready: false, w: 1, h: 1, opts };
  gl.bindTexture(t.target, t.tex);
  const one = new Uint8Array(opts.first ?? [0, 0, 0, 255]);
  if (t.target === gl.TEXTURE_2D) gl.texImage2D(t.target, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, one);
  else gl.texImage3D(t.target, 0, gl.RGBA, 1, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, one);
  wrapFor(t.target, { ...opts, mip: false });
  return t;
}
export function fill(t, w, h, format, type, internal, data) {
  gl.bindTexture(t.target, t.tex);
  gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1);
  gl.texImage2D(t.target, 0, internal, w, h, 0, format, type, data);
  wrapFor(t.target, t.opts);
  Object.assign(t, { w, h, ready: true });
  return t;
}
export function fillImage(t, image, grey = false) {
  gl.bindTexture(t.target, t.tex);
  gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1);
  gl.texImage2D(t.target, 0, grey ? gl.R8 : gl.RGB8, grey ? gl.RED : gl.RGB, gl.UNSIGNED_BYTE, image);
  if (t.opts.mip) gl.generateMipmap(t.target);
  wrapFor(t.target, t.opts);
  Object.assign(t, { w: image.width, h: image.height, ready: true });
}
export function fillArray(t, w, h, n, data) {
  gl.bindTexture(t.target, t.tex);
  gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1);
  gl.texImage3D(t.target, 0, gl.R8, w, h, n, 0, gl.RED, gl.UNSIGNED_BYTE, data);
  if (t.opts.mip) gl.generateMipmap(t.target);
  wrapFor(t.target, t.opts);
  Object.assign(t, { w, h, n, ready: true });
}
/** A colour ramp as a strip of 256, from a table of stops over [from, to]. */
export function ramp(t, table, from, to, stops) {
  const d = new Uint8Array(256 * 4);
  for (let i = 0; i < 256; i++) {
    const c = stops(table, from + (to - from) * i / 255);
    d.set([c[0], c[1], c[2], 255], i * 4);
  }
  return fill(t, 256, 1, gl.RGBA, gl.UNSIGNED_BYTE, gl.RGBA8, d);
}
export function cube(t, n, fn) {
  const d = new Uint8Array(n ** 3 * 4);
  let i = 0;
  for (let b = 0; b < n; b++) for (let g = 0; g < n; g++) for (let r = 0; r < n; r++) {
    const c = fn([r, g, b].map((v) => v / (n - 1) * 255));
    d[i++] = c[0]; d[i++] = c[1]; d[i++] = c[2]; d[i++] = 255;
  }
  gl.bindTexture(t.target, t.tex);
  gl.texImage3D(t.target, 0, gl.RGBA8, n, n, n, 0, gl.RGBA, gl.UNSIGNED_BYTE, d);
  gl.texParameteri(t.target, gl.TEXTURE_WRAP_R, gl.CLAMP_TO_EDGE);
  wrapFor(t.target, t.opts);
  t.ready = true;
}

// --- targets ------------------------------------------------------------------
class Target {
  constructor(mip) { this.mip = mip; this.fb = gl.createFramebuffer(); this.t = { target: gl.TEXTURE_2D, tex: gl.createTexture() }; }
  size(w, h) {
    if (this.w === w && this.h === h) return;
    this.w = w; this.h = h;
    gl.bindTexture(gl.TEXTURE_2D, this.t.tex);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, w, h, 0, gl.RGBA, gl.UNSIGNED_BYTE, null);
    wrapFor(gl.TEXTURE_2D, { mip: this.mip, nearest: !this.mip });
    gl.bindFramebuffer(gl.FRAMEBUFFER, this.fb);
    gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, this.t.tex, 0);
  }
}
const field = new Target(true), strokes = new Target(false);

const compose = new Program(`uniform sampler2D uField,uLines;uniform float uBlock,uDot;uniform vec2 uSize;
void main(){vec2 p=gl_FragCoord.xy;p.y+=uH-uSize.y;vec2 full=vec2(textureSize(uField,0));vec3 c;
if(uBlock<1.5)c=texelFetch(uField,ivec2(p),0).rgb;
else{vec2 b=(floor(vec2(p.x,uH-p.y)/uBlock)+.5)*uBlock;c=textureLod(uField,vec2(b.x,uH-b.y)/full,log2(uBlock)).rgb;}
vec2 d=vec2(p.x,uH-p.y)/uDot;ivec2 k=ivec2(d);int H=textureSize(uLines,0).y;
if(uBlock<1.5){vec4 s=texelFetch(uLines,ivec2(k.x,H-1-k.y),0)*.46;
for(int i=0;i<4;i++){ivec2 n=k+ivec2(i==0?1:i==1?-1:0,i==2?1:i==3?-1:0);s+=texelFetch(uLines,ivec2(n.x,H-1-n.y),0)*.2;}
s=min(s,1.);c=c*(1.-s.a)+s.rgb;}
else{vec4 s=texelFetch(uLines,ivec2(k.x,H-1-k.y),0);vec2 f=abs(fract(d)-.5);
float m=uDot<2.5?1.:step(max(f.x,f.y),.27);c=c*(1.-s.a*m)+s.rgb*m;}
// a grain of a half step, so a long gradient does not band
c+=(fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453)-.5)/255.*step(uBlock,1.5);
o=vec4(c,1);}`);
const flat = new Program(`uniform vec3 uInk;void main(){o=vec4(uInk,1);}`);

export const stage = {
  dpr: 1, w: 0, h: 0, block: 1, dot: 1,
  /** A frame begins: css size, and the block in css pixels (0 is the finest). */
  begin(w, h, dpr, css, bg) {
    const W = Math.round(w * dpr), H = Math.round(h * dpr);
    if (gl.canvas.width !== W || gl.canvas.height !== H) { gl.canvas.width = W; gl.canvas.height = H; }
    Object.assign(this, { w, h, dpr, W, H, block: css ? Math.max(1, Math.round(css * dpr)) : 1 });
    this.dot = this.block < 2 ? 1 : this.block / 2;
    const u = Math.max(16, this.block);
    this.FW = Math.ceil(W / u) * u; this.FH = Math.ceil(H / u) * u;
    field.size(this.FW, this.FH);
    strokes.size(this.FW / this.dot, this.FH / this.dot);
    shared.uH = this.FH; shared.uDpr = dpr;
    gl.disable(gl.DEPTH_TEST); gl.disable(gl.SCISSOR_TEST); gl.disable(gl.BLEND);
    gl.bindFramebuffer(gl.FRAMEBUFFER, strokes.fb);
    gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
    gl.bindFramebuffer(gl.FRAMEBUFFER, field.fb);
    gl.clearColor(bg[0] / 255, bg[1] / 255, bg[2] / 255, 1); gl.clear(gl.COLOR_BUFFER_BIT);
  },
  /** Draw into a tile's part of the fields; r is in css pixels. */
  field(r) {
    const { dpr, FH } = this, x = Math.round(r.x * dpr), y = Math.round(r.y * dpr), w = Math.round(r.w * dpr), h = Math.round(r.h * dpr);
    gl.bindFramebuffer(gl.FRAMEBUFFER, field.fb);
    gl.enable(gl.SCISSOR_TEST);
    gl.viewport(x, FH - y - h, w, h); gl.scissor(x, FH - y - h, w, h);
    shared.uRect = [x, y, w, h];
  },
  wipe(r, ink) { this.field(r); gl.disable(gl.BLEND); this.shade(flat, { uInk: c3(ink) }); this.lines(r); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); this.field(r); },
  lines(r) {
    const { dpr, dot, FH } = this, k = dpr / dot, x = Math.round(r.x * k), y = Math.round(r.y * k), w = Math.round(r.w * k), h = Math.round(r.h * k);
    gl.bindFramebuffer(gl.FRAMEBUFFER, strokes.fb);
    gl.enable(gl.SCISSOR_TEST);
    gl.viewport(x, FH / dot - y - h, w, h); gl.scissor(x, FH / dot - y - h, w, h);
  },
  shade(program, uniforms, blend = false) {
    program.use(uniforms);
    if (blend) { gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); } else gl.disable(gl.BLEND);
    gl.bindVertexArray(null);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  },
  end() {
    gl.disable(gl.SCISSOR_TEST); gl.disable(gl.BLEND);
    if (this.block > 1) { gl.bindTexture(gl.TEXTURE_2D, field.t.tex); gl.generateMipmap(gl.TEXTURE_2D); }
    gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    gl.viewport(0, 0, this.W, this.H);
    compose.use({ uField: field.t, uLines: strokes.t, uBlock: this.block, uDot: this.dot, uSize: [this.W, this.H] });
    gl.bindVertexArray(null);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  },
};

/** Vertices on the card: attributes as [size, …] floats, interleaved. */
export class Mesh {
  constructor(sizes, data, dynamic = false) {
    this.stride = sizes.reduce((a, b) => a + b); this.use = dynamic ? gl.DYNAMIC_DRAW : gl.STATIC_DRAW;
    this.vao = gl.createVertexArray(); this.buf = gl.createBuffer();
    gl.bindVertexArray(this.vao); gl.bindBuffer(gl.ARRAY_BUFFER, this.buf);
    let at = 0;
    sizes.forEach((n, i) => { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, n, gl.FLOAT, false, this.stride * 4, at * 4); at += n; });
    gl.bindVertexArray(null);
    if (data) this.set(data);
  }
  set(data, n = data.length) {
    gl.bindBuffer(gl.ARRAY_BUFFER, this.buf);
    gl.bufferData(gl.ARRAY_BUFFER, data, this.use);
    this.n = n / this.stride;
  }
  draw(mode, first = 0, n = this.n) {
    gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
    gl.bindVertexArray(this.vao); gl.drawArrays(mode, first, n); gl.bindVertexArray(null);
  }
}
