// Jelo — "from plain to printed" scroll scene (homepage only).
// A photo of plain workwear; as you scroll, a red print line sweeps down the
// chest and the Jelo logo is printed onto the fabric behind it: halftone dots
// first, then solid ink, following the folds and shading of the sweatshirt.
// When it's done, the eye in the logo looks at you.
const section = document.querySelector('.printshow');
const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

if (section) {
  const steps = [...section.querySelectorAll('.printshow__steps li')];
  const bar = section.querySelector('.printshow__bar i');
  const frame = section.querySelector('.printshow__frame');
  const canvas = section.querySelector('.printshow__canvas');
  const img = section.querySelector('.printshow__img');
  const coarse = window.matchMedia('(pointer: coarse)').matches;
  // phones and small tablets: play on a loop like a gif instead of tying it to scroll
  const loopMQ = window.matchMedia('(max-width: 960px)');
  let loop = loopMQ.matches;
  let loopT = 0;
  loopMQ.addEventListener?.('change', (e) => { loop = e.matches; loopT = 0; });

  // loop timeline (seconds): plain + crop marks, print sweep, hold, ink fades, restart
  const CYCLE = 8.6;
  const loopState = (t) => {
    t %= CYCLE;
    if (t < 0.9) return [0.16 * (t / 0.9), 1];
    if (t < 5.0) {
      const k = (t - 0.9) / 4.1;
      const e = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
      return [0.16 + 0.84 * e, 1];
    }
    if (t < 7.6) return [1, 1];
    if (t < 8.3) return [1, 1 - (t - 7.6) / 0.7];
    return [0, 0];
  };

  const progressOf = () => {
    const r = section.getBoundingClientRect();
    const run = r.height - window.innerHeight;
    return run > 0 ? Math.min(1, Math.max(0, -r.top / run)) : 1;
  };
  let current = -1;
  const setStep = (p) => {
    const i = p < 0.18 ? 0 : p < 0.72 ? 1 : 2;
    if (i !== current) { current = i; steps.forEach((li, j) => li.classList.toggle('is-on', j === i)); }
    if (bar) bar.style.transform = `scaleX(${p})`;
  };

  if (reduced) {
    section.classList.add('is-static');
    setStep(1); setStep(1);
  } else {
    // captions follow scroll even if WebGL never starts
    let raf = 0;
    const onScroll = () => { if (loop) return; if (!raf) raf = requestAnimationFrame(() => { raf = 0; setStep(progressOf()); }); };
    window.addEventListener('scroll', onScroll, { passive: true });
    setStep(loop ? 0 : progressOf());

    // start WebGL when the section gets close
    const io = new IntersectionObserver((en) => {
      if (!en.some((e) => e.isIntersecting)) return;
      io.disconnect();
      start().catch((err) => { console.warn('Print scene disabled:', err); section.classList.add('is-static'); });
    }, { rootMargin: '100% 0px' });
    io.observe(section);
  }

  async function start() {
    const { Application, Assets, CanvasSource, Geometry, Mesh, Shader } = await import('./vendor/pixi.min.mjs');
    const dpr = Math.min(window.devicePixelRatio || 1, coarse ? 1.5 : 2);
    const app = new Application();
    const box = () => frame.getBoundingClientRect();
    await app.init({ canvas, width: box().width, height: box().height, backgroundAlpha: 0, antialias: false, autoDensity: true, resolution: dpr, autoStart: false, preference: 'webgl', powerPreference: 'low-power' });

    // the canvas is display-only: never let it block scrolling on touch screens
    if (app.renderer.events) app.renderer.events.autoPreventDefault = false;
    canvas.style.touchAction = 'auto';
    canvas.style.pointerEvents = 'none';

    const photo = await Assets.load(img.currentSrc || img.src);

    // logo masks: letters in red channel, the eye's white in green
    const lc = document.createElement('canvas');
    lc.width = 1500; lc.height = 440;
    const ctx = lc.getContext('2d');
    ctx.scale(5, 5);
    const sym = document.getElementById('jelo-logo');
    ctx.fillStyle = '#ff0000';
    sym.querySelectorAll('path').forEach((pth) => ctx.fill(new Path2D(pth.getAttribute('d')), 'evenodd'));
    ctx.fillStyle = '#00ff00';
    const almond = document.querySelector('#eye-clip path');
    ctx.fill(new Path2D(almond.getAttribute('d')));
    const logoSrc = new CanvasSource({ resource: lc });

    const VERT = `#version 300 es
precision highp float;
in vec2 aPosition; in vec2 aUV; out vec2 vUV;
uniform mat3 uProjectionMatrix; uniform mat3 uWorldTransformMatrix; uniform mat3 uTransformMatrix;
void main(){ mat3 m = uProjectionMatrix * uWorldTransformMatrix * uTransformMatrix;
  gl_Position = vec4((m * vec3(aPosition, 1.0)).xy, 0.0, 1.0); vUV = aUV; }`;

    const FRAG = `#version 300 es
precision highp float;
in vec2 vUV; out vec4 finalColor;
uniform sampler2D uPhoto;
uniform sampler2D uLogo;
uniform vec2  uRes;      // frame size, css px
uniform vec2  uImg;      // photo size, px
uniform vec4  uPlace;    // logo centre (image uv), logo width (image uv), unused
uniform float uP;        // scroll progress 0..1
uniform float uTime;
uniform vec2  uPupil;    // pupil offset, logo units
uniform float uRadius;
uniform float uFade;     // ink opacity (loop restart)

const vec3 CREAM = vec3(0.965, 0.953, 0.937);
const vec3 RED   = vec3(0.584, 0.0, 0.0);

float lum(vec3 c) { return dot(c, vec3(0.299, 0.587, 0.114)); }
float L(vec2 uv) { return lum(texture(uPhoto, uv).rgb); }
float LB(vec2 uv, vec2 px) {   // softened brightness: the folds, not the knit
  return 0.25 * (L(uv + vec2(px.x, 0.0) * 10.0) + L(uv - vec2(px.x, 0.0) * 10.0)
               + L(uv + vec2(0.0, px.y) * 10.0) + L(uv - vec2(0.0, px.y) * 10.0));
}
float roundBox(vec2 p, vec2 b, float r) { vec2 q = abs(p) - b + r; return length(max(q, 0.0)) + min(max(q.x, q.y), 0.0) - r; }

void main() {
  // gentle push-in on the chest while printing
  float zoomAmt = smoothstep(0.05, 0.4, uP) * (1.0 - smoothstep(0.75, 1.0, uP));
  vec2 focus = vec2(uPlace.x, uPlace.y);
  vec2 iuv = (vUV - focus) / (1.0 + 0.10 * zoomAmt) + focus;

  vec3 photo = texture(uPhoto, iuv).rgb;
  vec2 px = 1.0 / uImg;

  // fabric: local brightness, a blurred version, and its slope (the folds)
  float l0 = lum(photo);
  float lb = 0.0;
  for (int i = 0; i < 8; i++) {
    float a = float(i) * 0.785398;
    lb += L(iuv + vec2(cos(a), sin(a)) * px * 9.0);
  }
  lb /= 8.0;
  vec2 grad = vec2(LB(iuv + vec2(px.x * 14.0, 0.0), px) - LB(iuv - vec2(px.x * 14.0, 0.0), px),
                   LB(iuv + vec2(0.0, px.y * 14.0), px) - LB(iuv - vec2(0.0, px.y * 14.0), px));

  // logo space (0..1), warped by the folds
  float lw = uPlace.z;
  float lh = lw * (88.0 / 300.0) * (uImg.x / uImg.y);
  vec2 q = (iuv - focus) / vec2(lw, lh) + 0.5;
  q += grad * vec2(0.25, 0.6);

  vec4 m = vec4(0.0);
  if (q.x > 0.0 && q.x < 1.0 && q.y > 0.0 && q.y < 1.0) m = texture(uLogo, q);
  float letters = m.r;
  float eyeWhite = m.g;
  vec2 lu = q * vec2(300.0, 88.0);
  float pupil = (1.0 - smoothstep(7.0, 7.8, length(lu - vec2(254.59, 51.89) - uPupil))) * eyeWhite;

  // the print line: travels from above the logo to below it
  float s = smoothstep(0.18, 0.68, uP);
  float lineY = mix(-0.35, 1.35, s);
  float cov = clamp((lineY - q.y) / 0.45, 0.0, 1.0);

  // halftone: dots grow behind the line until they merge into solid ink
  vec2 cell = vUV * uRes / 4.5;
  float d = length(fract(cell) - 0.5);
  float r = cov * 0.74;
  float dots = 1.0 - smoothstep(r - 0.05, r + 0.03, d);

  // ink sits in the fabric: takes on its shading and a little of its grain
  float shade = clamp(mix(1.0, lb / max(LB(focus, px * 6.0), 0.03), 0.8), 0.7, 1.2);
  float grain = (l0 - lb) * 0.35;
  vec3 col = photo;
  col = mix(col, CREAM * shade + grain, letters * dots * 0.94 * uFade);
  col = mix(col, CREAM * shade + grain, pupil * dots * 0.96 * uFade);

  // a soft sheen sweeps over the fresh ink once printing ends
  float sweep = mix(-0.4, 1.6, smoothstep(0.66, 0.82, uP));
  float ink = max(letters, pupil) * dots * uFade;
  col += exp(-pow((q.x * 0.9 + q.y * 0.35 - sweep) * 5.0, 2.0)) * ink * 0.18;

  // the print head: a thin red light with a white core across the chest
  float live = smoothstep(0.0, 0.06, s) * (1.0 - smoothstep(0.94, 1.0, s));
  float across = smoothstep(-0.45, -0.25, q.x) * (1.0 - smoothstep(1.25, 1.45, q.x));
  float dy = (q.y - lineY) * lh * uRes.y;          // distance in px
  float core = exp(-dy * dy / 2.0);
  float glow = exp(-dy * dy / 260.0);
  col += (RED * 1.4 * glow * 0.55 + vec3(1.0, 0.85, 0.85) * core * 0.75) * across * live;

  // printer's crop marks around the artwork before it's printed
  float marks = 0.0;
  {
    vec2 g = q * vec2(lw * uRes.x, lh * uRes.y);     // logo space in px
    vec2 size = vec2(lw * uRes.x, lh * uRes.y);
    vec2 pad = vec2(18.0);
    vec2 lo = -pad, hi = size + pad;
    float len = 16.0;
    float th = 0.8;
    float vx = min(abs(g.x - lo.x), abs(g.x - hi.x));
    float vy = min(abs(g.y - lo.y), abs(g.y - hi.y));
    float nearCx = step(min(g.x - lo.x, hi.x - g.x), len) * step(lo.x - 1.0, g.x) * step(g.x, hi.x + 1.0);
    float nearCy = step(min(g.y - lo.y, hi.y - g.y), len) * step(lo.y - 1.0, g.y) * step(g.y, hi.y + 1.0);
    marks = max((1.0 - smoothstep(th, th + 1.0, vx)) * nearCy, (1.0 - smoothstep(th, th + 1.0, vy)) * nearCx);
  }
  float markShow = smoothstep(0.02, 0.12, uP) * (1.0 - smoothstep(0.6, 0.72, uP));
  col = mix(col, CREAM, marks * markShow * 0.8);

  // rounded frame
  float sd = roundBox((vUV - 0.5) * uRes, uRes * 0.5, uRadius);
  float a = 1.0 - smoothstep(-1.0, 0.5, sd);
  finalColor = vec4(col * a, a);
}`;

    const shader = Shader.from({
      gl: { vertex: VERT, fragment: FRAG },
      resources: {
        uPhoto: photo.source,
        uLogo: logoSrc,
        uniforms: {
          uRes: { value: [1, 1], type: 'vec2<f32>' },
          uImg: { value: [photo.width, photo.height], type: 'vec2<f32>' },
          uPlace: { value: [0.513, 0.548, 0.37, 0], type: 'vec4<f32>' },
          uP: { value: 0, type: 'f32' },
          uTime: { value: 0, type: 'f32' },
          uPupil: { value: [0, 0], type: 'vec2<f32>' },
          uRadius: { value: 32, type: 'f32' },
          uFade: { value: 1, type: 'f32' },
        },
      },
    });
    const mesh = new Mesh({
      geometry: new Geometry({ attributes: { aPosition: [0, 0, 1, 0, 1, 1, 0, 1], aUV: [0, 0, 1, 0, 1, 1, 0, 1] }, indexBuffer: [0, 1, 2, 0, 2, 3] }),
      shader,
    });
    app.stage.addChild(mesh);
    const u = shader.resources.uniforms.uniforms;

    const fit = () => {
      const b = box();
      app.renderer.resize(b.width, b.height);
      mesh.scale.set(b.width, b.height);
      u.uRes = [b.width, b.height];
      u.uRadius = parseFloat(getComputedStyle(frame).borderTopLeftRadius) || 0;
    };
    new ResizeObserver(fit).observe(frame);
    fit();
    section.classList.add('has-gl');

    // the printed eye looks at the pointer (or drifts on touch screens)
    const look = { x: 0, y: 0, tx: 0, ty: 0 };
    window.addEventListener('pointermove', (e) => {
      if (e.pointerType === 'touch') return;
      const b = box();
      const ex = b.left + b.width * (0.513 + 0.37 * (254.59 / 300 - 0.5));
      const ey = b.top + b.height * 0.548;
      const dx = e.clientX - ex, dy = e.clientY - ey;
      const k = 1 / (Math.hypot(dx, dy) + 120);
      look.tx = dx * k * 4.2; look.ty = dy * k * 1.8;
    }, { passive: true });

    let visible = true, p = progressOf(), t = 0, last = performance.now();
    new IntersectionObserver((en) => {
      const v = en[0].isIntersecting;
      if (v && !visible) loopT = 0;   // start the loop from the beginning each time it comes into view
      visible = v;
    }, { threshold: 0.25 }).observe(section);
    const frameLoop = (now) => {
      requestAnimationFrame(frameLoop);
      if (!visible) { last = now; return; }
      const dt = Math.min((now - last) / 1000, 0.05);
      last = now; t += dt;
      let fade = 1;
      if (loop) {
        loopT += dt;
        [p, fade] = loopState(loopT);
        setStep(p);
      } else {
        p += (progressOf() - p) * (1 - Math.pow(0.0005, dt));
      }
      u.uFade = fade;
      if (coarse) { look.tx = Math.sin(t * 0.6) * 3.0; look.ty = Math.sin(t * 0.43) * 1.0; }
      look.x += (look.tx - look.x) * (1 - Math.pow(0.002, dt));
      look.y += (look.ty - look.y) * (1 - Math.pow(0.002, dt));
      u.uP = p;
      u.uTime = t;
      u.uPupil = [look.x, look.y];
      app.render();
    };
    requestAnimationFrame(frameLoop);
  }
}
