import {project} from './space.js';

function glow(ctx, x, y, r, rgb, gain) {
  const light = ctx.createRadialGradient(x, y, 0, x, y, r);
  for (const [offset, alpha] of [[0, 1], [.12, .76], [.32, .28], [.58, .08], [1, 0]]) {
    light.addColorStop(offset, 'rgba(' + rgb + ',' + alpha * gain + ')');
  }
  ctx.fillStyle = light;
  ctx.fillRect(x-r, y-r, r*2, r*2);
}

function circle(ctx, x, y, r, stroke = false) {
  ctx.beginPath();
  ctx.arc(x, y, r, 0, Math.PI * 2);
  if (stroke) ctx.stroke();
  else ctx.fill();
}

function beacon(ctx, x, y, r, t) {
  ctx.save();
  ctx.translate(x, y);
  ctx.scale(r, r);
  glow(ctx, 0, 0, 132, '100,165,255', .56);
  glow(ctx, 0, 0, 63 + 4*Math.sin(t*1.7), '187,223,255', .92);
  glow(ctx, 0, 0, 24, '240,250,255', .98);
  for (let i = 0; i < 34; i++) {
    ctx.rotate(i < 4 ? Math.PI / 2 : 2.4);
    const length = i < 4 ? 96 + 5*Math.sin(t) : 23 + 34*Math.cos(i*35)**2;
    const beam = ctx.createLinearGradient(0, 0, length, 0);
    beam.addColorStop(0, i < 4 ? '#ffffff' : '#deeaff42');
    beam.addColorStop(1, '#a2d8ff00');
    ctx.fillStyle = beam;
    ctx.beginPath();
    ctx.moveTo(0, -2.6);
    ctx.lineTo(length, 0);
    ctx.lineTo(0, 2.6);
    ctx.fill();
  }
  ctx.fillStyle = 'white';
  circle(ctx, 0, 0, 6);
  ctx.restore();
}

export function starLayer(canvas) {
  const ctx = canvas.getContext('2d');
  let hits = [], core;
  const nearest = (x, y, radius) => {
    let result;
    for (const star of hits) {
      const distance = Math.hypot(star.x - x, star.y - y);
      if (distance < radius) {
        result = star;
        radius = distance;
      }
    }
    if (core && Math.hypot(core.x-x, core.y-y) < radius) return core;
    return result;
  };

  function draw(view, time, projects, selected, mouse, paused) {
    const {clientWidth: w, clientHeight: h} = canvas;
    const unit = Math.max(.66, Math.min(w/1320, h/730));
    ctx.setTransform(canvas.width/w, 0, 0, canvas.height/h, 0, 0);
    ctx.clearRect(0, 0, w, h);
    ctx.globalCompositeOperation = 'lighter';
    const center = project(view, 0, .265, 0);
    const cx = center.u*w, cy = center.v*h;
    core = {x: cx, y: cy};
    ctx.save();
    ctx.translate(cx, cy + .066*h*view.zoom);
    ctx.scale(1, .36);
    glow(ctx, 0, 0, w*.47, '127,177,255', .21);
    ctx.restore();
    beacon(ctx, cx, cy, unit*Math.sqrt(view.zoom), time);
    if (Math.hypot(mouse.u*w-cx, mouse.v*h-cy) < 20) {
      ctx.strokeStyle = '#e4f5ffb0';
      circle(ctx, cx, cy, 22, true);
    }

    hits = [];
    for (const repo of projects) {
      const p = project(view, repo.x, repo.y, repo.z);
      if (p.u < 0 || p.u > 1 || p.v < 0 || p.v > 1) continue;
      hits.push({repo, x: p.u*w, y: p.v*h, depth: p.depth});
    }
    const hover = nearest(mouse.u*w, mouse.v*h, 20);
    const active = selected || hover?.repo;
    if (active) {
      const target = hits.find(star => star.repo === active);
      if (target) {
        const others = hits.filter(s => s.repo !== active && s.repo.category === active.category);
        const dist = s => Math.hypot(s.x - target.x, s.y - target.y);
        others.sort((a, b) => dist(a) - dist(b));
        ctx.strokeStyle = '#b0d8ff55';
        ctx.lineWidth = .8;
        ctx.beginPath();
        for (const star of others.slice(0, 3)) {
          ctx.moveTo(target.x, target.y);
          ctx.lineTo(star.x, star.y);
        }
        ctx.stroke();
      }
    }
    for (const {repo, x, y, depth} of hits) {
      const focus = repo === active;
      const phase = (repo.id % 100) + time*(1 + (repo.id % 9) * .22);
      const light = 3.05 + (repo.id % 19)/12 + Math.min(4, .75*Math.log2(1 + repo.stars));
      const radius = (focus ? 1.44 : 1) * light * unit * (1 + depth*.14) * view.zoom**.28;
      const rgb = ['114,182,255', '201,224,255', '136,185,255', '255,187,128'][repo.id % 4];
      ctx.globalAlpha = active && !focus && repo.category !== active.category ? .26 : .87 + .13*Math.sin(phase);
      glow(ctx, x, y, 7.4*radius, rgb, .59);
      glow(ctx, x, y, 2.5*radius, rgb, .94);
      ctx.fillStyle = '#fff';
      circle(ctx, x, y, radius*.85);
      if (focus || repo.recent) {
        const progress = paused ? .32 : (time*.39 + repo.id%7/7) % 1;
        ctx.strokeStyle = focus ? '#ffffffec' : 'rgba(175,218,255,' + (.85-progress*.8) + ')';
        ctx.lineWidth = 1;
        circle(ctx, x, y, focus ? Math.max(13, radius*2.6) : radius+3+progress*16, true);
      }
    }
    ctx.globalAlpha = 1;
    return hover;
  }
  return {draw, nearest};
}
