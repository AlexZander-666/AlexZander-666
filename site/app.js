import {camera, project, createDust} from './space.js';
import {starLayer} from './stars.js';

const $ = selector => document.querySelector(selector);
const sky = $('#sky'), tip = $('#tip'), motion = $('#motion');
const dialog = $('dialog'), input = $('input'), results = $('#results');
const touch = matchMedia('(pointer: coarse)').matches;
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
const clamp = (n, min, max) => Math.min(max, Math.max(min, n));
const mouse = {u: -2, v: -2, age: 2};
const pointers = new Map();
const initial = {yaw: 0, pitch: 0, zoom: 1, dx: 0, dy: 0};
const pose = {...initial}, target = {...initial};
let paused = reduced.matches, dragged = false, pending = false;
let repos = [], projects = [], owner, categories, category, selected;
let dust, stars, time = 0, last = 0, width, height, density;

function resize() {
  width = sky.clientWidth;
  height = sky.clientHeight;
  density = Math.min(devicePixelRatio, 2, 2600 / width);
  for (const canvas of sky.querySelectorAll('canvas')) {
    canvas.width = Math.round(width*density);
    canvas.height = Math.round(height*density);
  }
  requestFrame();
}

function requestFrame() {
  if (!pending && !document.hidden && !dialog.open) {
    pending = true;
    requestAnimationFrame(render);
  }
}

function render(now) {
  pending = false;
  if (dialog.open || !width || !height) return;
  const dt = Math.min(.06, (now - last) / 1000);
  last = now;
  if (!paused) {
    time += dt;
    mouse.age = Math.min(2, mouse.age + dt);
    if (!selected && !pointers.size && mouse.u < 0 && target.zoom === 1) {
      target.yaw += dt * .023;
    }
  }
  const ease = reduced.matches ? 1 : 1 - Math.exp(-dt * (pointers.size ? 34 : 12));
  let moving = false;
  for (const key of Object.keys(pose)) {
    pose[key] += (target[key] - pose[key]) * ease;
    if (Math.abs(pose[key] - target[key]) > .0001) moving = true;
  }
  const view = camera(pose.yaw, pose.pitch, pose.zoom);
  view.dx = pose.dx;
  view.dy = pose.dy;
  const size = density * clamp(Math.sqrt(width * height / 1036800), .64, 2);
  dust(view, time, mouse, size);
  showTip(stars.draw(view, time, projects, selected, mouse, paused));
  if (!paused || moving) requestFrame();
}

function showTip(hit) {
  tip.hidden = !hit || !!selected || !!pointers.size;
  if (!tip.hidden) {
    const text = hit.repo ? hit.repo.name + '   ★ ' + hit.repo.stars
      : Math.abs(target.pitch) > .8 ? '回到初始视角' : '俯瞰旋臂';
    if (tip.textContent !== text) tip.textContent = text;
    const x = clamp(hit.x - tip.offsetWidth/2, 8, width-tip.offsetWidth-8);
    const y = hit.y > tip.offsetHeight+24 ? hit.y-tip.offsetHeight-18 : hit.y+18;
    tip.style.transform = 'translate(' + x + 'px,' + y + 'px)';
  }
  sky.style.cursor = pointers.size ? 'grabbing' : hit ? 'pointer' : 'grab';
}

function setMotion(value) {
  paused = value;
  if (paused) mouse.age = 2;
  motion.setAttribute('aria-label', paused ? '播放动画' : '暂停动画');
  motion.title = motion.getAttribute('aria-label');
  motion.querySelector('path').setAttribute('d', paused ? 'M7 5 18 12 7 19Z' : 'M8 5v14M16 5v14');
  requestFrame();
}

function reset() {
  selected = null;
  $('#info').hidden = true;
  document.body.classList.remove('focused', 'exploring');
  // Return by the shortest orbit, even after many revolutions.
  Object.assign(target, initial, {yaw: Math.round(pose.yaw / (2*Math.PI)) * 2*Math.PI});
  requestFrame();
}

function focusProject(repo, keyboard = false) {
  selected = repo;
  const p = project(camera(pose.yaw, pose.pitch, 1.65), repo.x, repo.y, repo.z);
  Object.assign(target, {yaw: pose.yaw, pitch: pose.pitch, zoom: 1.65,
    dx: .5-p.u, dy: (width < 600 ? .29 : .34)-p.v});
  $('#name').textContent = repo.name;
  $('#description').textContent = repo.description;
  $('#facts').textContent = [categories[repo.category], repo.language, '★ ' + repo.stars,
    new Date(repo.pushed).toLocaleDateString('zh-CN') + ' 更新'].filter(Boolean).join('　');
  $('#visit').href = 'https://github.com/' + owner + '/' + encodeURIComponent(repo.name);
  $('#info').hidden = false;
  document.body.classList.add('focused');
  if (keyboard) $('#visit').focus({preventScroll: true});
  requestFrame();
}

function filter(key) {
  category = Object.hasOwn(categories, key) ? key : 'all';
  projects = repos.filter(r => category === 'all' || r.category === category);
  for (const button of $('#filters').children) button.setAttribute('aria-pressed', button.value === category);
  const action = touch ? '轻点亮星查看仓库，双指缩放' : '点击亮星查看仓库，拖动旋转，滚轮缩放';
  $('#guide').textContent = projects.length ? projects.length + ' 个项目 · ' + action : '此分类暂无公开仓库';
  reset();
}

function makeFilters() {
  for (const [key, label] of Object.entries({all:'全部', ...categories})) {
    const button = document.createElement('button');
    button.value = key;
    button.textContent = label;
    const count = document.createElement('small');
    count.textContent = repos.filter(r => key === 'all' || key === r.category).length;
    button.append(count);
    button.onclick = () => {
      history.replaceState(null, '', key === 'all' ? location.pathname : '#' + key);
      filter(key);
    };
    $('#filters').append(button);
  }
  window.onhashchange = () => filter(location.hash.slice(1));
  filter(location.hash.slice(1));
}

function search() {
  const query = input.value.trim().toLowerCase();
  results.replaceChildren();
  for (const repo of repos) {
    const label = categories[repo.category];
    const text = [repo.name, repo.language, label, repo.description].join(' ').toLowerCase();
    if (!text.includes(query)) continue;
    const result = document.createElement('button');
    result.textContent = repo.name;
    const info = document.createElement('small');
    info.textContent = label + '　★ ' + repo.stars;
    result.append(info);
    result.onclick = () => {
      dialog.close();
      if (!projects.includes(repo)) {
        history.replaceState(null, '', location.pathname);
        filter('all');
      }
      focusProject(repo, true);
    };
    results.append(result);
  }
  if (!results.childElementCount) {
    const empty = document.createElement('p');
    empty.textContent = '没有匹配的仓库，试试项目名或编程语言。';
    results.append(empty);
  }
  results.scrollTop = 0;
}

function openSearch() {
  input.value = '';
  search();
  dialog.showModal();
  input.focus();
}

function zoom(factor, u = .5, v = .5) {
  if (selected) reset();
  const scale = clamp(target.zoom * factor, .75, 3.8) / target.zoom;
  target.zoom *= scale;
  const bound = Math.max(0, (target.zoom - 1)/2);
  target.dx = clamp((u-.5)*(1-scale) + scale*target.dx, -bound, bound);
  target.dy = clamp((v-.5)*(1-scale) + scale*target.dy, -bound, bound);
  document.body.classList.toggle('exploring', target.zoom > 1.16 || Math.abs(target.pitch) > .22);
  requestFrame();
}

function rotate(yaw, pitch) {
  if (selected) reset();
  target.yaw += yaw;
  target.pitch = clamp(target.pitch + pitch, -1.35, 1.35);
  document.body.classList.toggle('exploring', target.zoom > 1.16 || Math.abs(target.pitch) > .22);
  requestFrame();
}

function updatePointer(e) {
  mouse.u = e.clientX / width;
  mouse.v = e.clientY / height;
  showTip(stars.nearest(e.clientX, e.clientY, 20));
  requestFrame();
}

function leave() {
  mouse.u = mouse.v = -2;
  tip.hidden = true;
  requestFrame();
}

function pinch() {
  const [a, b] = pointers.values();
  return Math.max(1, Math.hypot(a.x-b.x, a.y-b.y));
}

function controls() {
  for (const b of document.querySelectorAll('button[aria-label]')) b.title = b.getAttribute('aria-label');
  $('#search').onclick = openSearch;
  input.oninput = search;
  input.onkeydown = event => {
    if (event.key === 'Enter' || event.key === 'ArrowDown') {
      event.preventDefault();
      const first = results.querySelector('button');
      if (event.key === 'Enter') first?.click();
      else first?.focus();
    }
  };
  results.onkeydown = e => {
    if (e.key === 'ArrowDown') (e.target.nextElementSibling || input).focus();
    if (e.key === 'ArrowUp') (e.target.previousElementSibling || input).focus();
  };
  dialog.onclose = requestFrame;
  dialog.onclick = e => {
    const box = dialog.getBoundingClientRect();
    if (e.clientX < box.left || e.clientX > box.right || e.clientY < box.top || e.clientY > box.bottom) dialog.close();
  };
  motion.onclick = () => setMotion(!paused);
  $('#home').onclick = reset;
  $('#back').onclick = reset;
  $('#in').onclick = () => zoom(1.3);
  $('#out').onclick = () => zoom(1/1.3);
  sky.onwheel = e => {
    e.preventDefault();
    zoom(Math.exp(-clamp(e.deltaY, -140, 140) * .0025), e.clientX/width, e.clientY/height);
  };
  sky.onpointerdown = e => {
    if (e.button !== 0) return;
    sky.setPointerCapture(e.pointerId);
    pointers.set(e.pointerId, {x:e.clientX, y:e.clientY, startX:e.clientX, startY:e.clientY});
    dragged = pointers.size > 1;
    updatePointer(e);
  };
  sky.onpointermove = e => {
    const p = pointers.get(e.pointerId);
    if (!p) return updatePointer(e);
    const oldDistance = pointers.size === 2 ? pinch() : 0;
    const dx = e.clientX - p.x, dy = e.clientY - p.y;
    p.x = e.clientX;
    p.y = e.clientY;
    if (oldDistance) {
      const [a, b] = pointers.values();
      zoom(pinch()/oldDistance, (a.x+b.x)/2/width, (a.y+b.y)/2/height);
    } else if (dragged || Math.hypot(p.x-p.startX, p.y-p.startY) > 4) {
      dragged = true;
      rotate(dx*5/width, dy*2.8/height);
    }
    leave();
  };
  sky.onpointerup = e => {
    if (!pointers.delete(e.pointerId)) return;
    if (!dragged) {
      const hit = stars.nearest(e.clientX, e.clientY, e.pointerType === 'touch' ? 24 : 20);
      if (hit?.repo) focusProject(hit.repo);
      else if (hit && !selected && Math.abs(target.pitch) <= .8) {
        Object.assign(target, {pitch: 1.35, zoom: .88, dx: 0, dy: 0});
        document.body.classList.add('exploring');
      }
      else if (hit) reset();
      else if (selected) reset();
      else if (!paused) mouse.age = 0;
    }
    if (e.pointerType === 'touch' || dragged) leave();
    else updatePointer(e);
  };
  sky.onpointercancel = e => { pointers.delete(e.pointerId); leave(); };
  sky.onpointerleave = leave;
  document.addEventListener('keydown', e => {
    if (dialog.open || e.ctrlKey || e.altKey || e.metaKey) return;
    const actions = {
      '/': openSearch, Escape: reset, '0': reset, '+': () => zoom(1.2), '=': () => zoom(1.2),
      '-': () => zoom(1/1.2), ArrowLeft: () => rotate(-.14, 0), ArrowRight: () => rotate(.14, 0),
      ArrowUp: () => rotate(0, -.1), ArrowDown: () => rotate(0, .1),
    };
    if (e.key === 'Enter' && e.target === sky) openSearch();
    if (Object.hasOwn(actions, e.key)) {
      e.preventDefault();
      actions[e.key]();
    }
  });
  reduced.onchange = () => setMotion(reduced.matches);
  window.addEventListener('resize', resize);
  document.addEventListener('visibilitychange', requestFrame);
}

async function start() {
  const response = await fetch('./repos.json', {cache: 'no-cache'});
  if (!response.ok) throw Error('Repository index: ' + response.status);
  ({owner, repos, categories} = await response.json());
  repos.slice(0, 3).forEach(r => { r.recent = true; });
  dust = createDust($('#dust'));
  stars = starLayer($('#stars'));
  controls();
  resize();
  setMotion(paused);
  makeFilters();
}

start().catch(error => {
  console.error(error);
  $('#guide').textContent = '星图加载失败，请刷新或返回 GitHub 查看项目。';
});
