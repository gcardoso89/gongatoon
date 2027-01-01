// The film screen. A new clip arrives as a wall of paper tiles that turn over, drawn with WebGL.
(() => {
  const stage = document.getElementById('stage'), pause = document.getElementById('pause'), canvas = document.getElementById('flip');
  const video = document.getElementById('screen'), still = document.getElementById('frames');
  const buttons = [...document.querySelectorAll('[data-clip],[data-watch]')];
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const sound = document.getElementById('sound'), play = document.getElementById('play');
  let loud = false, hushed = false; // browsers only allow sound after a tap; hushed: the reader chose Mute
  let paused = calm.matches, visible = false, raf = 0, current = null;

  const flip = (() => {
    const gl = canvas.getContext('webgl', { alpha: false, antialias: false }); if (!gl) return null;
    const VS = 'attribute vec2 p; varying vec2 uv; void main(){ uv = p*0.5+0.5; gl_Position = vec4(p,0.,1.); }';
    const FS = `precision highp float; varying vec2 uv; uniform sampler2D a, b; uniform float t;
    void main(){
      vec2 g = vec2(12.0, 7.0), c = floor(uv*g), l = fract(uv*g) - 0.5, m = (c+0.5)/g;
      float n = fract(sin(dot(c, vec2(12.99,78.23)))*43758.5);
      float s = clamp((t*1.75 - m.x*0.55 - (1.0-m.y)*0.1 - n*0.1)/1.0, 0.0, 1.0); s = s*s*(3.0-2.0*s);
      float k = cos(s*3.14159), w = abs(k); vec2 q = vec2(l.x/max(w,0.001), l.y*(1.0+(1.0-w)*0.12*sign(k)*l.x*2.0));
      if (abs(q.x) > 0.5 || abs(q.y) > 0.5) { gl_FragColor = vec4(0.078,0.078,0.172,1.0); return; }
      vec2 u = (c + q + 0.5)/g; u.y = 1.0-u.y;
      vec3 col = k > 0.0 ? texture2D(a, u).rgb : texture2D(b, u).rgb;
      gl_FragColor = vec4(mix(col, vec3(0.99,0.985,0.97), (1.0-w)*0.75), 1.0);
    }`;
    const prog = gl.createProgram();
    for (const [type, src] of [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, FS]]) { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); gl.attachShader(prog, s); }
    gl.linkProgram(prog); if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) return null;
    gl.useProgram(prog);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0); gl.bindAttribLocation(prog, 0, 'p'); gl.vertexAttribPointer(gl.getAttribLocation(prog, 'p'), 2, gl.FLOAT, false, 0, 0);
    const tex = ['a', 'b'].map((n, i) => {
      const t = gl.createTexture(); gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, t); gl.uniform1i(gl.getUniformLocation(prog, n), i);
      for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v);
      return t;
    });
    const load = (i, src) => { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, tex[i]); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, src); };
    const ut = gl.getUniformLocation(prog, 't');
    return { load, draw: t => { gl.viewport(0, 0, canvas.width, canvas.height); gl.uniform1f(ut, t); gl.drawArrays(gl.TRIANGLES, 0, 3); } };
  })();

  // Some viewers block video, so the one-file preview plays each clip from a sheet of pictures (window.FRAMES).
  const reel = { on: false, img: null, info: null, at: 0, last: 0, raf: 0 };
  function drawReel(now) {
    reel.raf = 0; if (!reel.on) return;
    const { cols, count, fps, w, h } = reel.info;
    if (!paused && visible) reel.at += Math.min((now - reel.last) / 1000, 0.5) * fps;
    reel.last = now;
    const n = Math.floor(reel.at) % count;
    still.getContext('2d').drawImage(reel.img, n % cols * w, Math.floor(n / cols) * h, w, h, 0, 0, w, h);
    if (!paused && visible) reel.raf = requestAnimationFrame(drawReel);
  }
  const roll = () => { if (reel.on && !reel.raf) { reel.last = performance.now(); reel.raf = requestAnimationFrame(drawReel); } };
  function fallback() {
    if (current.dataset.watch) return;
    const clip = current.dataset.clip, info = (window.FRAMES || window.BACKUP || {})[clip];
    sound.hidden = true;
    if (!info || reel.on) { if (!info) pause.hidden = true; return; }
    const img = new Image();
    img.onload = async () => {
      let sheet = img; try { sheet = await createImageBitmap(img); } catch (e) { /* the picture itself works too */ }
      if (current.dataset.clip !== clip) return;
      Object.assign(reel, { on: true, img: sheet, info, at: 0 });
      still.width = info.w; still.height = info.h; still.hidden = false; roll();
    };
    img.src = info.src;
  }

  // The buttons are icons: data-on picks the drawing, and the label says what a press does.
  const icon = (b, on, label) => { b.dataset.on = on; b.title = label; b.setAttribute('aria-label', label); };
  const sync = () => {
    icon(pause, !paused, paused ? 'Play' : 'Pause');
    video.muted = !loud; icon(sound, loud, loud ? 'Mute' : 'Turn on sound');
    if (reel.on) roll();
    else if (!current || current.dataset.watch || window.FRAMES) return;
    else if (paused || !visible) video.pause();
    else video.play().catch(e => { // the browser wants a tap first, for example in low power mode
      if (e.name !== 'NotAllowedError') return;
      if (loud) { loud = false; sync(); } else { paused = true; icon(pause, false, 'Play'); }
    });
  };
  const endFlip = () => { cancelAnimationFrame(raf); canvas.hidden = true; };
  const showing = () => reel.on ? still : video.readyState >= 2 ? video : current && current.querySelector('img');

  function load(button) {
    current = button; reel.on = false; still.hidden = true; pause.hidden = sound.hidden = false;
    const img = button.querySelector('img');
    buttons.forEach(b => b.setAttribute('aria-pressed', b === button));
    video.poster = img.src; video.setAttribute('aria-label', img.alt);
    play.hidden = !button.dataset.watch;
    if (button.dataset.watch) { // a film on YouTube: its picture, and a link
      play.href = button.dataset.watch; pause.hidden = sound.hidden = true; video.removeAttribute('src'); video.load();
    } else if (window.FRAMES) fallback(); else video.src = button.dataset.clip;
    sync();
  }

  // The new picture turns over at once. The clip takes its place as soon as it has loaded.
  function show(button) {
    endFlip();
    const img = button.querySelector('img'); let ok = false;
    if (flip && !calm.matches) try {
      canvas.width = Math.min(stage.clientWidth * Math.min(devicePixelRatio, 1.5), 1280); canvas.height = canvas.width * 9 / 16;
      flip.load(0, showing() || img); flip.load(1, img); flip.draw(0); canvas.hidden = false; ok = true;
    } catch (e) { canvas.hidden = true; }
    paused = false; loud = !hushed; load(button);
    if (!ok) return;
    let start = 0;
    const step = now => {
      start = start || now; const t = (now - start) / 1100;
      if (t >= 1) return endFlip();
      try { flip.load(1, showing()); flip.draw(t); } catch (e) { return endFlip(); }
      raf = requestAnimationFrame(step);
    };
    raf = requestAnimationFrame(step);
  }

  video.addEventListener('error', fallback);
  buttons.forEach((b, i) => { b.setAttribute('aria-pressed', i === 0); b.addEventListener('click', () => show(b)); });
  sound.addEventListener('click', () => { loud = !loud; hushed = !loud; if (loud) paused = false; sync(); });
  pause.addEventListener('click', () => { paused = !paused; sync(); });
  new IntersectionObserver(es => {
    visible = es[0].isIntersecting;
    if (visible && !current) load(buttons[0]); else sync();
  }, { threshold: 0.2 }).observe(stage);

  document.querySelectorAll('[data-copy]').forEach(b => b.addEventListener('click', async () => {
    const code = b.previousElementSibling;
    try { await navigator.clipboard.writeText(code.textContent); b.textContent = 'Copied'; }
    catch (e) { getSelection().selectAllChildren(code); b.textContent = 'Selected'; }
    setTimeout(() => b.textContent = 'Copy', 1800);
  }));
})();
