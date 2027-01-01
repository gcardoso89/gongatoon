// 324 sheets of paper become a film, as the page scrolls or, on phones and tablets, with a Next button:
// a flock, a script, a character chosen, a storyboard, the character built up, its places, a film strip, one big picture,
// and a film with one shot swapped.
(() => {
  let canvas = document.getElementById('paper'), pen = null; const reel = document.getElementById('reel');
  const scenes = [...reel.querySelectorAll('.scene')], root = document.documentElement;
  const gl = canvas.getContext('webgl2', { antialias: true, alpha: false, powerPreference: 'low-power' });

  const SIDE = 18, N = SIDE * SIDE, H = 0.5625, TAU = Math.PI * 2;
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  let quiet = calm.matches; // no movement until the reader asks for it
  const rnd = (() => { let s = 7; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();
  const R = Array.from({ length: N }, () => [rnd(), rnd(), rnd(), rnd()]);
  const bgs = scenes.map(s => [1, 3, 5].map(i => parseInt(s.dataset.bg.slice(i, i + 2), 16) / 255));

  // ---- quaternions
  const euler = (x, y, z) => {
    const a = Math.cos(x / 2), b = Math.sin(x / 2), c = Math.cos(y / 2), d = Math.sin(y / 2), e = Math.cos(z / 2), f = Math.sin(z / 2);
    return [b * c * e + a * d * f, a * d * e - b * c * f, a * c * f + b * d * e, a * c * e - b * d * f];
  };
  const basis = (x, y, z) => { // columns x, y, z to quaternion
    const t = x[0] + y[1] + z[2]; let s;
    if (t > 0) { s = Math.sqrt(t + 1) * 2; return [(y[2] - z[1]) / s, (z[0] - x[2]) / s, (x[1] - y[0]) / s, s / 4]; }
    if (x[0] > y[1] && x[0] > z[2]) { s = Math.sqrt(1 + x[0] - y[1] - z[2]) * 2; return [s / 4, (y[0] + x[1]) / s, (z[0] + x[2]) / s, (y[2] - z[1]) / s]; }
    if (y[1] > z[2]) { s = Math.sqrt(1 + y[1] - x[0] - z[2]) * 2; return [(y[0] + x[1]) / s, s / 4, (z[1] + y[2]) / s, (z[0] - x[2]) / s]; }
    s = Math.sqrt(1 + z[2] - x[0] - y[1]) * 2; return [(z[0] + x[2]) / s, (z[1] + y[2]) / s, s / 4, (x[1] - y[0]) / s];
  };
  const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const norm = v => { const l = Math.hypot(...v) || 1; return [v[0] / l, v[1] / l, v[2] / l]; };
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const smooth = v => v * v * (3 - 2 * v);

  // ---- formations: (i, time, time since it came up) to [x, y, z, scale, quaternion, picture, look, flap, curl, piece of the casting picture]
  // look: -1 blank paper, 0 writing, 1 pencil sketch, 2 colour, 3 a piece of the finished picture
  const flight = (i, t) => {
    const r = R[i], a = r[0] * TAU + t * (0.10 + r[1] * 0.07), rad = 1.5 + r[2] * 3.4;
    return [Math.cos(a) * rad * 1.05 + 1.0, Math.sin(a * 2 + r[3] * 5) * 0.55 + (r[3] - 0.5) * 4.6 + Math.sin(a) * 0.7, Math.sin(a) * rad * 0.75 - 0.6];
  };
  const pics = (c, r) => (c * 3 + r * 5) % 16;
  // Pictures in assets/casting.jpg (2048 by 2048): x, y, width, height
  const PIC = {
    draft: [0, 0, 1024, 576], room: [1024, 0, 1024, 576], balcony: [0, 1750, 448, 252], map: [1612, 1180, 432, 243], yes: [1612, 1430, 384, 216],
    option0: [0, 576, 474, 578], option1: [480, 576, 474, 578], option2: [960, 576, 474, 578],
    body0: [1440, 576, 267, 600], body1: [1710, 576, 267, 600], face: [0, 1176, 448, 567],
    mood0: [460, 1176, 380, 321], mood1: [844, 1176, 380, 321], mood2: [1228, 1176, 380, 321], mood3: [460, 1500, 380, 321], mood4: [844, 1500, 380, 321], mood5: [1228, 1500, 380, 321],
  };
  // sheet j of a picture laid out in c columns and r rows, turned by yaw as a whole and by flip on its own
  const card = (j, c, r, [px, py, pw, ph], wide, x, y, z, yaw, flip = 0) => {
    const w = wide / c, a = j % c, b = Math.floor(j / c), X = (a - c / 2 + 0.5) * w;
    return [x + X * Math.cos(yaw), y + (r / 2 - 0.5 - b) * w * H, z - X * Math.sin(yaw), w * 1.012, euler(0, yaw + flip, 0), 0, 2, 0, 0, [(px + a * pw / c) / 2048, (py + b * ph / r) / 2048, pw / c / 2048, ph / r / 2048]];
  };
  const loose = (i, t) => { // spare sheets, drifting behind
    const r = R[i], a = r[0] * TAU + t * 0.08;
    return [Math.cos(a) * (2.6 + r[1] * 1.2), (r[2] - 0.5) * 5 + Math.sin(t * 0.5 + i) * 0.1, -2.6 - r[3] * 1.4, 0.3, euler(a, a * 1.3, 0), 0, -1, 0.2, 0];
  };
  const FORMS = [
    (i, t) => {
      const p = flight(i, t), q = flight(i, t + 0.06), y = norm([q[0] - p[0], q[1] - p[1], q[2] - p[2]]);
      const x = norm(cross(y, [0, 0.75, 0.66])), z = cross(x, y);
      return [...p, 0.26 + R[i][1] * 0.3, basis(x, y, z), i % 16, -1, 0.5 + 0.5 * Math.sin(t * (4 + R[i][2] * 3) + i), 0];
    },
    (i, t) => { // the script: pages winding up in a loose spiral
      const k = i / N, a = k * TAU * 5.5 + t * 0.09, rad = 0.95 + k * 1.15;
      return [Math.cos(a) * rad, (k - 0.5) * 4.6 + Math.sin(t * 0.6 + i) * 0.03, Math.sin(a) * rad, 0.62, euler(-0.12, Math.PI / 2 - a, (R[i][0] - 0.5) * 0.2), i % 16, 0, 0, 0.35];
    },
    (i, t, u) => { // choosing: three versions of one character, and a yes for one of them
      const k = u % 11, pick = smooth(clamp((k - 2.6) / 0.9)) * (1 - smooth(clamp((k - 9.8) / 0.9)));
      if (i < 234) {
        const n = Math.floor(i / 78), mid = n === 1, wide = 1.8 * (1 + pick * (mid ? 0.38 : -0.24));
        const hop = Math.sin(Math.PI * clamp((k - 0.5 - n * 0.65) / 0.8)) * 0.5; // each one steps forward in turn
        return card(i % 78, 6, 13, PIC['option' + n], wide, (n - 1) * (2 + pick * 0.3), (mid ? pick * 0.2 : 0) + Math.sin(t * 0.8 + n) * 0.04, hop + pick * (mid ? 0.7 : -1.3), (1 - n) * 0.16 + Math.sin(t * 0.6 + n * 2) * 0.07);
      }
      if (i < 259) { const pop = smooth(clamp((k - 3.4) / 0.6)) * pick; return card(i - 234, 5, 5, PIC.yes, 0.001 + 1.3 * pop, 0.95, -1.42, 1.5, (1 - pop) * 2.4 + Math.sin(t) * 0.08); }
      return loose(i, t);
    },
    (i, t) => { // the storyboard: a wall of small pads
      const c = i % 5, r = Math.floor(i / 5) % 6, d = Math.floor(i / 30), s = 1.04;
      return [(c - 2) * 1.17, (2.5 - r) * 0.72, -d * 0.012, s, euler(0, 0, (R[i % 30][0] - 0.5) * 0.09 + (R[i][1] - 0.5) * 0.02), pics(c, r), 1, 0, 0.05 + 0.05 * Math.sin(t + c + r)];
    },
    (i, t, u) => { // building up: the character sheet, piece by piece: front and back, close-up, expressions
      const k = u % 14; let n, j, c, r, wide, x, y, part;
      if (i < 128) { n = i >> 6; j = i % 64; c = 4; r = 16; part = 'body' + n; wide = 1.117; x = -2.437 + n * 1.22; y = 0.641; }
      else if (i < 164) { n = 2; j = i - 128; c = 4; r = 9; part = 'face'; wide = 1.986; x = 0.438; y = 0.641; }
      else if (i < 308) { // two expressions beside the close-up, four below
        n = Math.floor((i - 164) / 24); j = (i - 164) % 24; c = 4; r = 6; part = 'mood' + n; wide = 1.46;
        x = n < 2 ? 2.265 : -2.265 + (n - 2) * 1.51; y = n < 2 ? 1.282 - n * 1.282 : -1.282; n += 3;
      }
      else return loose(i, t);
      const e = smooth(clamp((k - 0.9 - n * 0.32 - (1 - j / (c * r)) * 0.5 - R[i][0] * 0.2) / 0.7)) * (1 - smooth(clamp((k - 12.9 - R[i][1] * 0.4) / 0.6)));
      const s = card(j, c, r, PIC[part], wide, x, y, 0, Math.sin(t * 0.7 + n * 1.1) * 0.05, (1 - e) * Math.PI), far = 1 - e;
      s[0] += far * (R[i][0] * 1.8 - clamp((s[0] + 3) / 6) * 1.8); // never over the text on the left
      s[1] += far * (R[i][1] - 0.5) * 2.4; s[2] += far * (R[i][2] * 1.8 - 0.4);
      return s;
    },
    (i, t, u) => { // the places: an early version of a room turns into the chosen one, with its map and the view from its balcony
      const k = u % 12;
      if (i < 144) {
        const c = i % 12, r = Math.floor(i / 12), d = c * 0.07 + r * 0.03, go = clamp((k - 2.6 - d) / 0.7), back = clamp((k - 10 - d) / 0.7), f = back > 0 ? back : go;
        const chosen = back > 0 ? back < 0.5 : go >= 0.5, a = smooth(f) * Math.PI;
        const s = card(i, 12, 12, chosen ? PIC.room : PIC.draft, 5.2, 0, 0.74, 0, 0, f < 0.5 ? a : a - Math.PI);
        s[2] += Math.sin(f * Math.PI) * 0.35; return s;
      }
      if (i < 272) {
        const n = i < 208 ? 0 : 1, j = (i - 144) % 64, e = smooth(clamp((u - 1 - n * 0.5 - (j % 8) * 0.06) / 0.7));
        return card(j, 8, 8, n ? PIC.balcony : PIC.map, 2.55, n ? 1.325 : -1.325, -1.49 - (1 - e) * 1.2, (1 - e) * 0.8, 0, (1 - e) * Math.PI);
      }
      if (i < 297) {
        const pop = smooth(clamp((k - 4.6) / 0.6)) * (1 - smooth(clamp((k - 9.6) / 0.4)));
        return card(i - 272, 5, 5, PIC.yes, 0.001 + 1.2 * pop, 2.3, 2.05, 0.7, (1 - pop) * 2.4 + Math.sin(t) * 0.08);
      }
      return loose(i, t);
    },
    (i, t) => { // the scenes: one long strip of film
      // three turns; both ends sit at the back, so every picture is full size all the way across the front
      const M = 26, n = (((i % M) + t * 0.3) % M + M) % M, u = n / M, a = (u - 0.5) * TAU * 3, rad = 2.4 - Math.floor(i / M) * 0.003;
      const edge = smooth(clamp(Math.min(n, M - n) / 0.9)), rise = 4.8 / (TAU * 3);
      return [Math.sin(a) * rad, (u - 0.5) * 4.8, Math.cos(a) * rad - 0.6, 1.72 * edge + 0.001, euler(0, a, Math.atan2(rise, 2.4)), (i % M) * 3 % 16, 2, 0, -0.36];
    },
    (i, t) => { // the finished film: every sheet is a piece of one picture
      const c = i % SIDE, r = Math.floor(i / SIDE), w = 6 / SIDE;
      return [(c - SIDE / 2 + 0.5) * w, (SIDE / 2 - 0.5 - r) * w * H, Math.sin(t * 0.9 + c * 0.35 + r * 0.2) * 0.035, w * 1.014, [0, 0, 0, 1], 0, 3, 0, 0];
    },
    (i, t) => { // one shot comes out, turns into a new one and goes back
      const c = i % SIDE, r = Math.floor(i / SIDE), w = 6.1 / SIDE, x = (c - SIDE / 2 + 0.5) * w, y = (SIDE / 2 - 0.5 - r) * w * 0.64;
      if (i !== 7 * SIDE + 11) return [x, y, 0, w * 0.93, [0, 0, 0, 1], pics(c, r), 2, 0, 0];
      const k = (t % 7) / 7, out = smooth(clamp(k / 0.2)) * (1 - smooth(clamp((k - 0.78) / 0.2))), turn = smooth(clamp((k - 0.3) / 0.24));
      return [x * (1 - out), y * (1 - out), out * 1.6 + 0.01, w * 0.93 + out * 2.5, euler(0, turn < 0.5 ? turn * Math.PI : (turn - 1) * Math.PI, 0), turn < 0.5 ? pics(c, r) : 1, 2, 0, 0];
    },
  ];

  // ---- shaders
  const VS = `#version 300 es
  layout(location=0) in vec2 p; layout(location=1) in vec4 a; layout(location=2) in vec4 q; layout(location=3) in vec4 b; layout(location=4) in vec4 piece;
  uniform vec4 view; uniform float aspect; out vec2 uv; out vec3 w; flat out vec3 info; flat out int id; flat out vec4 part;
  vec3 turn(vec4 q, vec3 v){ return v + 2.0*cross(q.xyz, cross(q.xyz, v) + q.w*v); }
  void main(){
    uv = p + 0.5; id = gl_InstanceID; info = b.xyz; part = piece;
    vec3 v = vec3(p.x, p.y*${H}, 0.0);
    float f = b.z*1.1; v = vec3(sign(v.x)*abs(v.x)*cos(f), v.y, abs(v.x)*sin(f) + b.w*v.x*v.x);
    w = turn(q, v*a.w) + a.xyz;
    vec3 c = w*view.z; float d = 11.0 - c.z;
    gl_Position = vec4(c.x*3.4/aspect + view.x*d, c.y*3.4 + view.y*d, (d-10.0)*1.02*0.9, d);
  }`;
  const FS = `#version 300 es
  precision highp float; precision highp int;
  in vec2 uv; in vec3 w; flat in vec3 info; flat in int id; flat in vec4 part; uniform sampler2D stills, whole, casting; uniform vec3 bg; out vec4 o;
  float hash(float n){ return fract(sin(n*12.9898)*43758.5453); }
  vec2 cell(vec2 u){ float k = floor(info.x + 0.5); return (vec2(mod(k,4.0), floor(k/4.0)) + mix(vec2(0.012), vec2(0.988), clamp(u,0.0,1.0)))/4.0; }
  float lum(vec2 u){ return dot(textureLod(stills, cell(u), 0.6).rgb, vec3(0.3,0.59,0.11)); }
  void main(){
    float look = info.y; vec3 paper = vec3(0.992,0.988,0.98), ink = vec3(0.09,0.21,0.35), col = paper;
    vec2 u = vec2(uv.x, 1.0-uv.y);
    if (gl_FrontFacing) {
      if (look < 1.0) {
        float row = floor(u.y*9.0), f = fract(u.y*9.0), len = 0.45 + 0.45*hash(row + float(id));
        float aa = fwidth(u.y*9.0), line = smoothstep(0.3-aa,0.3+aa,f)*smoothstep(0.62+aa,0.62-aa,f)*step(0.09,u.x)*step(u.x,len)*step(0.5,row)*step(row,7.5);
        col = mix(col, ink, line*0.62*clamp(look+1.0,0.0,1.0)*clamp(1.0-look,0.0,1.0));
      }
      vec2 m = vec2(0.035, 0.06), e = (u-m)/(1.0-2.0*m); float inside = step(0.0,min(min(e.x,e.y),min(1.0-e.x,1.0-e.y)));
      if (look > 0.0 && look < 3.0) {
        vec2 px = vec2(1.0/300.0, 1.0/170.0);
        float gx = lum(e+vec2(px.x,0.0))-lum(e-vec2(px.x,0.0)), gy = lum(e+vec2(0.0,px.y))-lum(e-vec2(0.0,px.y)), l = lum(e);
        float edge = smoothstep(0.04,0.2,length(vec2(gx,gy)));
        float hatch = smoothstep(0.35,0.65,abs(fract((e.x*1.78+e.y)*34.0)-0.5)*2.0)*smoothstep(0.42,0.12,l)*0.45;
        vec3 pencil = mix(paper, ink, clamp(edge*0.85+hatch,0.0,0.9));
        vec3 full = texture(stills, cell(e)).rgb;
        float wash = clamp(((look-1.0)*1.3 - e.x*0.8 - 0.05*sin(e.y*17.0+info.x))/0.22, 0.0, 1.0);
        col = mix(col, mix(pencil, full, wash), inside*clamp(look,0.0,1.0));
      }
      if (part.z > 0.0) col = mix(col, texture(casting, part.xy + clamp(u,0.0,1.0)*part.zw).rgb, clamp((look-1.4)*4.0,0.0,1.0));
      if (look > 2.0) {
        vec2 g = (vec2(float(id % ${SIDE}), float(id / ${SIDE})) + u)/${SIDE}.0;
        col = mix(col, textureLod(whole, g, 0.0).rgb, clamp(look-2.0,0.0,1.0));
      }
    } else col = paper*0.93;
    vec3 n = normalize(cross(dFdx(w), dFdy(w)));
    float light = mix(0.83 + 0.18*abs(dot(n, normalize(vec3(0.35,0.55,0.8)))), 1.0, clamp(look-1.6,0.0,1.0)*0.75);
    o = vec4(mix(col*light, bg, clamp((-w.z-0.4)*0.17, 0.0, 0.6)), 1.0);
  }`;
  const compile = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(s)); return s; };

  const data = new Float32Array(N * 16);
  let U, buf, ready = false;
  function setup() {
    const prog = gl.createProgram();
    gl.attachShader(prog, compile(gl.VERTEX_SHADER, VS)); gl.attachShader(prog, compile(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(prog); gl.useProgram(prog);
    U = Object.fromEntries(['view', 'aspect', 'bg', 'stills', 'whole', 'casting'].map(n => [n, gl.getUniformLocation(prog, n)]));
    const nx = 8, verts = []; // even number of columns, so the fold runs down the middle
    for (let i = 0; i < nx; i++) { const x = i / nx - 0.5, X = (i + 1) / nx - 0.5; verts.push(x, -0.5, X, -0.5, x, 0.5, x, 0.5, X, -0.5, X, 0.5); }
    gl.bindVertexArray(gl.createVertexArray());
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(verts), gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.bufferData(gl.ARRAY_BUFFER, data.byteLength, gl.DYNAMIC_DRAW);
    for (let k = 1; k < 5; k++) { gl.enableVertexAttribArray(k); gl.vertexAttribPointer(k, 4, gl.FLOAT, false, 64, (k - 1) * 16); gl.vertexAttribDivisor(k, 1); }
    gl.enable(gl.DEPTH_TEST);
    gl.uniform1i(U.stills, 0); gl.uniform1i(U.whole, 1); gl.uniform1i(U.casting, 2);
    ['stills', 'finished', 'casting'].forEach((id, unit) => {
      const img = document.getElementById(id), tex = gl.createTexture();
      const put = source => {
        gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, tex);
        if (source) { try { gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, source); gl.generateMipmap(gl.TEXTURE_2D); } catch (e) { return; } }
        else gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array([225, 225, 235, 255]));
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, source ? gl.LINEAR_MIPMAP_LINEAR : gl.LINEAR);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
        wake();
      };
      put(null);
      if (img.complete && img.naturalWidth) put(img); else img.addEventListener('load', () => put(img), { once: true });
    });
    ready = true;
  }

  // ---- backup for browsers without WebGL: the same sheets, drawn flat
  let pencil = null;
  function sketch(img) { // the pictures as pencil drawings
    const c = document.createElement('canvas'), w = c.width = 1024, h = c.height = 576, x = c.getContext('2d');
    x.drawImage(img, 0, 0, w, h);
    try {
      const d = x.getImageData(0, 0, w, h), s = d.data, l = new Float32Array(w * h);
      for (let i = 0; i < l.length; i++) l[i] = s[i * 4] * 0.3 + s[i * 4 + 1] * 0.59 + s[i * 4 + 2] * 0.11;
      for (let i = 0; i < l.length; i++) {
        const e = clamp((Math.abs(l[i] - (l[i + 1] || 0)) + Math.abs(l[i] - (l[i + w] || 0)) - 8) / 40);
        s[i * 4] = 250 - e * 200; s[i * 4 + 1] = 249 - e * 200; s[i * 4 + 2] = 247 - e * 170;
      }
      x.putImageData(d, 0, 0);
    } catch (e) { /* plain pictures then */ }
    return c;
  }
  const order = Array.from({ length: N }, (_, i) => i);
  function drawFlat(bg, cx, cy, zoom) {
    const stills = document.getElementById('stills'), whole = document.getElementById('finished'), casting = document.getElementById('casting'), dpr = canvas.width / W;
    const has = stills.complete && stills.naturalWidth, big = whole.complete && whole.naturalWidth;
    if (has && !pencil) pencil = sketch(stills);
    pen.setTransform(1, 0, 0, 1, 0, 0); pen.globalAlpha = 1;
    pen.fillStyle = `rgb(${bg.map(v => Math.round(v * 255))})`; pen.fillRect(0, 0, canvas.width, canvas.height);
    order.sort((a, b) => data[a * 16 + 2] - data[b * 16 + 2]);
    const cut = (img, k) => { const w = (img.naturalWidth || img.width) / 4, h = (img.naturalHeight || img.height) / 4; pen.drawImage(img, k % 4 * w + 2, (k >> 2) * h + 2, w - 4, h - 4, -0.465, -0.44, 0.93, 0.88); };
    for (const i of order) {
      const o = i * 16, s = data[o + 3], x = data[o + 4], y = data[o + 5], z = data[o + 6], w = data[o + 7], look = data[o + 9], k = Math.round(data[o + 8]) & 15;
      const f = 3.4 * HH / 2 / (11 - data[o + 2] * zoom) * zoom * dpr, wide = s * Math.cos(data[o + 10] * 1.1) * f, high = s * H * f;
      const ax = (1 - 2 * (y * y + z * z)) * wide, ay = 2 * (x * y + w * z) * wide, bx = 2 * (x * y - w * z) * high, by = (1 - 2 * (x * x + z * z)) * high;
      const front = ax * by - ay * bx > 0;
      pen.setTransform(ax, -ay, -bx, by, (1 + cx) * canvas.width / 2 + data[o] * f, (1 - cy) * canvas.height / 2 - data[o + 1] * f);
      pen.globalAlpha = 1 - clamp((-data[o + 2] * zoom - 0.4) * 0.17, 0, 0.6);
      pen.fillStyle = front ? '#fdfcfa' : '#e6e5e3'; pen.fillRect(-0.5, -0.5, 1, 1);
      if (!front) continue;
      const base = pen.globalAlpha;
      if (look > -0.5 && look < 0.6) { pen.fillStyle = '#7b8a9e'; for (let r = 1; r < 8; r++) pen.fillRect(-0.4, r / 9 - 0.47, 0.35 + 0.45 * R[(i + r * 7) % N][0], 0.035); }
      if (data[o + 14] > 0 && look > 1.4) {
        if (casting.complete && casting.naturalWidth) pen.drawImage(casting, data[o + 12] * 2048, data[o + 13] * 2048, data[o + 14] * 2048, data[o + 15] * 2048, -0.5, -0.5, 1, 1);
      } else if (has && look >= 0.6 && look < 2.9) {
        if (look < 1.95) cut(pencil, k);
        if (look > 1) { pen.globalAlpha = base * clamp(look - 1); cut(stills, k); }
      }
      if (big && look > 2) { pen.globalAlpha = base * clamp(look - 2); const a = whole.naturalWidth / SIDE, b = whole.naturalHeight / SIDE; pen.drawImage(whole, i % SIDE * a, Math.floor(i / SIDE) * b, a, b, -0.5, -0.5, 1, 1); }
    }
  }
  function flat() {
    if (gl) { const c = canvas.cloneNode(); canvas.replaceWith(c); canvas = c; }
    pen = canvas.getContext('2d'); if (!pen) throw Error('no canvas');
    ['stills', 'finished', 'casting'].forEach(id => document.getElementById(id).addEventListener('load', () => wake(), { once: true }));
    ready = true;
  }

  // ---- phones and tablets: one screen, moved on by buttons
  const touch = matchMedia('(max-width:860px),(pointer:coarse)'), $ = id => document.getElementById(id);
  let step = 0, move = null;
  function go(n) {
    step = clamp(n, 0, scenes.length - 1);
    scenes.forEach((s, i) => s.classList.toggle('on', i === step));
    $('back').hidden = !step; $('motion').hidden = !quiet; $('tourbar').classList.toggle('first', !step);
    $('count').textContent = step ? `${step} of ${scenes.length - 1}` : '';
    $('next').textContent = !step ? `See how it works in ${scenes.length - 1} steps` : step < scenes.length - 1 ? 'Next' : 'See the films';
    if (pos !== null && pos !== step) move = { from: pos, to: step, t: 0, length: 1.5 + 0.12 * Math.abs(step - pos) };
    wake();
  }
  function mode() {
    root.classList.toggle('tour', touch.matches); $('tourbar').hidden = !touch.matches;
    move = null; pos = null; go(step); resize();
  }
  $('next').addEventListener('click', () => step < scenes.length - 1 ? go(step + 1) : $('films').scrollIntoView());
  $('back').addEventListener('click', () => go(step - 1));
  $('motion').addEventListener('click', () => { quiet = false; go(step); });
  document.querySelectorAll('a[href="#steps"]').forEach(a => a.addEventListener('click', e => { if (touch.matches) { e.preventDefault(); go(1); scrollTo(0, 0); } }));

  // ---- a place in the story: 0 is the flock, 8 the swapped shot
  const target = () => {
    if (touch.matches) return step;
    const vh = innerHeight; let p = 0;
    for (let k = 1; k < scenes.length; k++) p += clamp((vh * 0.95 - scenes[k].getBoundingClientRect().top) / (vh * 0.95));
    return p;
  };
  let W = 0, HH = 0, textEnd = 0, tops = [];
  function resize() {
    const dpr = Math.min(devicePixelRatio || 1, 1.75);
    W = canvas.clientWidth; HH = canvas.clientHeight;
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(HH * dpr);
    textEnd = scenes[1].querySelector('.copy').getBoundingClientRect().right;
    const top = reel.getBoundingClientRect().top; // where the text starts on each screen
    tops = scenes.map(s => s.querySelector('.copy').firstElementChild.getBoundingClientRect().top - top); wake();
  }

  const NONE = [0, 0, 0, 0], began = {};
  function frame(p, t) {
    const k = Math.min(Math.floor(p), FORMS.length - 1), next = Math.min(k + 1, FORMS.length - 1), f = p - k;
    const from = FORMS[k], to = FORMS[next];
    for (const n in began) if (+n !== k && (+n !== next || !f)) delete began[n];
    began[k] ??= t; if (f) began[next] ??= t;
    const u = quiet ? 7 : t - began[k], v = quiet ? 7 : t - (began[next] ?? t);
    for (let i = 0; i < N; i++) {
      const s = smooth(clamp(f * 1.55 - R[i][3] * 0.55)), o = i * 16;
      const A = from(i, t, u), B = s > 0 ? to(i, t, v) : A, arc = Math.sin(s * Math.PI);
      for (let j = 0; j < 4; j++) data[o + j] = A[j] + (B[j] - A[j]) * s;
      data[o] += arc * (R[i][0] - 0.5) * 2.2; data[o + 1] += arc * (R[i][1] - 0.5) * 2.2; data[o + 2] += arc * (R[i][2] - 0.2) * 1.6;
      const a = A[4], b = B[4], sign = a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3] < 0 ? -1 : 1;
      let l = 0;
      for (let j = 0; j < 4; j++) { const v = data[o + 4 + j] = a[j] + (b[j] * sign - a[j]) * s; l += v * v; }
      l = Math.sqrt(l) || 1; for (let j = 0; j < 4; j++) data[o + 4 + j] /= l;
      data[o + 8] = s < 0.5 ? A[5] : B[5]; data[o + 9] = A[6] + (B[6] - A[6]) * s;
      data[o + 10] = A[7] + (B[7] - A[7]) * s + arc * 0.35; data[o + 11] = A[8] + (B[8] - A[8]) * s;
      const piece = (s < 0.5 ? A[9] : B[9]) || NONE; for (let j = 0; j < 4; j++) data[o + 12 + j] = piece[j];
    }
    const c = smooth(clamp((f - 0.25) / 0.45)), bg = bgs[k].map((v, j) => v + (bgs[next][j] - v) * c);
    root.classList.toggle('night', bg[0] * 0.3 + bg[1] * 0.59 + bg[2] * 0.11 < 0.46);
    const narrow = W <= 860 && HH > 480, hero = 1 - clamp(p);
    // The picture keeps to the free part of the screen: right of the text, or above it on phones.
    const left = narrow ? W * 0.04 : textEnd + W * 0.035, room = W * 0.96 - left;
    const tour = touch.matches, floor = tour ? tops[k] + (tops[next] - tops[k]) * smooth(f) - 20 : HH * 0.5, roof = tour ? 72 : HH * 0.08;
    const high = narrow ? (tour ? (floor - roof) / HH : 0.4) : 0.8, cx = (left + room / 2) / W * 2 - 1, cy = narrow ? (tour ? 1 - (floor + roof) / HH : 0.42) : 0;
    const zoom = Math.min(room / HH * 2 * 11 / (3.4 * 6.2), high * 11 / (3.4 * 2.4)) * (1 + hero * 0.3);
    if (pen) return drawFlat(bg, cx, cy, zoom);
    gl.viewport(0, 0, canvas.width, canvas.height); gl.clearColor(...bg, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.uniform4f(U.view, cx, cy, zoom, 0);
    gl.uniform1f(U.aspect, W / HH); gl.uniform3f(U.bg, ...bg);
    gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.bufferSubData(gl.ARRAY_BUFFER, 0, data);
    gl.drawArraysInstanced(gl.TRIANGLES, 0, 48, N);
  }

  let raf = 0, last = 0, time = 3, pos = null, seen = true, told = 0;
  function tick(now) {
    raf = 0; if (!ready) return;
    const dt = Math.min((now - last) / 1000 || 0, 0.05); last = now;
    const goal = target(); if (pos === null) pos = goal;
    if (quiet) { pos = Math.round(goal); time = 3; move = null; }
    else if (touch.matches) {
      time += dt;
      if (move) { move.t += dt / move.length; const e = clamp(move.t); pos = move.from + (move.to - move.from) * (0.5 - Math.cos(e * Math.PI) / 2); if (e === 1) move = null; }
      else pos = goal;
    }
    else { pos += (goal - pos) * (1 - Math.exp(-dt * 7)); if (Math.abs(goal - pos) < 0.0005) pos = goal; time += dt; }
    frame(pos, time);
    if (Math.round(pos) !== told) document.dispatchEvent(new CustomEvent('step', { detail: told = Math.round(pos) }));
    if (seen && !document.hidden && !quiet) wake();
  }
  function wake() { if (!raf && seen && !document.hidden) raf = requestAnimationFrame(tick); }

  try { if (gl) setup(); else flat(); } catch (e) {
    try { flat(); } catch (e) {
      root.classList.add('no-gl'); scenes.forEach(s => s.style.background = s.hasAttribute('data-night') ? '#54b6c0' : s.dataset.bg); return;
    }
  }
  new IntersectionObserver(es => { seen = es[0].isIntersecting; wake(); }).observe(reel);
  new ResizeObserver(resize).observe(canvas);
  addEventListener('scroll', wake, { passive: true });
  document.addEventListener('visibilitychange', wake);
  calm.addEventListener('change', () => { quiet = calm.matches; go(step); });
  touch.addEventListener('change', mode);
  if (document.fonts) document.fonts.ready.then(resize);
  canvas.addEventListener('webglcontextlost', e => { e.preventDefault(); ready = false; });
  canvas.addEventListener('webglcontextrestored', () => { setup(); wake(); });
  mode();
})();
