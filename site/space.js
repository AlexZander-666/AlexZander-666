// Use the same camera for WebGL particles, hit testing and the Canvas renderer.
export function camera(yaw, pitch, zoom) {
  const s = Math.sin(yaw), c = Math.cos(yaw), t = Math.sin(pitch), d = Math.cos(pitch);
  return {
    matrix: new Float32Array([c, s*t, -s*d, 0, d, t, s, -c*t, c*d]),
    zoom, dx: 0, dy: 0,
  };
}

export function project(view, x, y, z) {
  const m = view.matrix;
  const v = 1.7 * (y - 0.5);
  const depth = m[2]*x + m[5]*v + m[8]*z;
  const scale = view.zoom / (1 - 0.14*depth);
  return {
    u: 0.5 + view.dx + 0.5 * (m[0]*x + m[6]*z) * scale,
    v: 0.5 + view.dy + (m[1]*x + m[4]*v + m[7]*z) * scale / 1.7,
    depth,
  };
}

function particles(count) {
  const data = new Float32Array(count * 8);
  let seed = 666;
  const random = () => ((seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) / 4294967296);
  for (let i = 0; i < count; i++) {
    const radius = 1.22 * random() ** 0.62;
    // Four diffuse spiral arms become visible when looking down on the dome.
    const azimuth = random() * Math.PI * 2;
    const angle = azimuth + .18 * Math.sin(4 * (azimuth - 3.3*radius));
    const height = -Math.log(1 - random()) * 0.135;
    const jitter = (random() + random() + random() - 1.5) * 0.043;
    const y = random() < 0.042 ? 0.18 + random() * 0.68 :
      0.30 + 0.228*radius**2 + 0.07*radius**4 + height + jitter;
    const white = Math.exp(-radius*radius*2.9 - height*6);
    const warm = random() < 0.17;
    const size = 0.42 + random() ** 4 * 1.48;
    const energy = (0.24 + random() ** 2 * 1.56) * Math.max(0, 1 - radius**6 * 0.52);
    data.set([radius * Math.cos(angle), y, radius * Math.sin(angle), size,
      warm ? 1 : 0.26 + 0.74*white, warm ? 0.73 : 0.55 + 0.45*white,
      warm ? 0.51 : 1, energy], i * 8);
  }
  return data;
}

const vertex = `
attribute vec4 pos;
attribute vec4 light;
uniform mat3 rotation;
uniform vec3 lens;
uniform vec3 frame;
uniform vec3 pointer;
varying vec3 color;
void main() {
  vec3 p = rotation * vec3(pos.x, (pos.y - .5) * 1.7, pos.z);
  float k = lens.z / (1. - .14 * p.z);
  vec2 uv = .5 + lens.xy + vec2(.5, 1./1.7) * p.xy * k;
  vec2 diff = (uv - pointer.xy) * vec2(frame.z, 1.);
  float proximity = exp(-dot(diff, diff) * 90.);
  float wave = length(diff) - pointer.z * .42;
  float ripple = exp(-wave * wave * 950.) * max(0., 1. - pointer.z * .65);
  uv += (uv - pointer.xy) * (proximity * .095 + ripple * .053);
  float phase = 25. * pos.x + 50. * pos.z + frame.x * (1. + pos.w);
  float pulse = .87 + .22 * sin(phase) + proximity * 1.5 + ripple * 3.;
  float fade = smoothstep(.105, .27, uv.y) * (1. - smoothstep(.56, .91, uv.y));
  float size = pos.w * frame.y * (1. + .12*p.z) * sqrt(lens.z);
  color = light.rgb * (light.a * pulse * fade);
  gl_Position = vec4(uv.x*2.-1., 1.-uv.y*2., 0., 1.);
  gl_PointSize = max(2., size * 7.);
}`;
const fragment = `
precision mediump float;
varying vec3 color;
void main() {
  vec2 d = gl_PointCoord - .5;
  float r = dot(d,d);
  float glow = exp(-r*94.) + .19*exp(-r*23.);
  gl_FragColor = vec4(color * glow, 1.);
}`;

function gpu(gl, data) {
  const program = gl.createProgram();
  for (const [type, code] of [[gl.VERTEX_SHADER, vertex], [gl.FRAGMENT_SHADER, fragment]]) {
    const shader = gl.createShader(type);
    gl.shaderSource(shader, code);
    gl.compileShader(shader);
    if (!gl.getShaderParameter(shader, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(shader));
    gl.attachShader(program, shader);
    gl.deleteShader(shader);
  }
  gl.linkProgram(program);
  if (!gl.getProgramParameter(program, gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(program));
  gl.useProgram(program);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, data, gl.STATIC_DRAW);
  for (const [i, name] of ['pos', 'light'].entries()) {
    const location = gl.getAttribLocation(program, name);
    gl.enableVertexAttribArray(location);
    gl.vertexAttribPointer(location, 4, gl.FLOAT, false, 32, i * 16);
  }
  gl.enable(gl.BLEND);
  gl.blendFunc(gl.ONE, gl.ONE);
  const uniforms = ['rotation', 'lens', 'frame', 'pointer'].map(key => gl.getUniformLocation(program, key));
  return (view, time, mouse, size) => {
    gl.viewport(0, 0, gl.canvas.width, gl.canvas.height);
    gl.clear(gl.COLOR_BUFFER_BIT);
    gl.uniformMatrix3fv(uniforms[0], false, view.matrix);
    gl.uniform3f(uniforms[1], view.dx, view.dy, view.zoom);
    gl.uniform3f(uniforms[2], time, size, gl.canvas.width / gl.canvas.height);
    gl.uniform3f(uniforms[3], mouse.u, mouse.v, mouse.age);
    gl.drawArrays(gl.POINTS, 0, data.length / 8);
  };
}

// No static fallback: even a browser without a GPU rotates real 3D points.
function software(canvas, data) {
  const ctx = canvas.getContext('2d');
  const colors = ['#88bcff', '#ffe0bb', '#eef6ff'];
  return (view, time, mouse, size) => {
    const { width, height } = canvas;
    ctx.clearRect(0, 0, width, height);
    for (let i = 0; i < data.length; i += 8) {
      const p = project(view, data[i], data[i+1], data[i+2]);
      if (p.u < 0 || p.u > 1 || p.v < 0.15 || p.v > 0.91) continue;
      const fade = Math.min(1, (0.91 - p.v)*3, (p.v - 0.15)*10);
      ctx.fillStyle = colors[data[i+6] < 1 ? 1 : data[i+4] < 0.5 ? 0 : 2];
      ctx.globalAlpha = Math.min(1, fade * data[i+7] * (0.84 + 0.15*Math.sin(time*2 + i)));
      const r = data[i+3] * size * 1.45 * Math.sqrt(view.zoom);
      ctx.fillRect(p.u * width - r/2, p.v * height - r/2, r, r);
    }
  };
}

export function createDust(canvas) {
  const gl = canvas.getContext('webgl', { antialias: false, alpha: false, depth: false });
  const data = particles(gl ? (innerWidth < 650 ? 18000 : 42000) : 9300);
  if (!gl) return software(canvas, data);
  canvas.style.mixBlendMode = 'screen';
  let draw = gpu(gl, data);
  canvas.addEventListener('webglcontextlost', event => event.preventDefault());
  canvas.addEventListener('webglcontextrestored', () => {
    draw = gpu(gl, data);
    window.dispatchEvent(new Event('resize'));
  });
  return (...args) => draw(...args);
}
