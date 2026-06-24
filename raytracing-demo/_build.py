import os

DIR = os.path.dirname(os.path.abspath(__file__))

def write(name, content):
    path = os.path.join(DIR, name)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'{name} written ({len(content)} bytes)')

# ===== DEMO 1: LAYOUT =====
write('demo1-layout.html', r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Raytracing Demo — Layout Prototype</title>
<style>
*,*::before,*::after{margin:0;padding:0;box-sizing:border-box}
:root{--panel-w:300px;--bar-h:48px;--bg:#111318;--panel-bg:#181b22;--border:#2a2e38;--text:#d0d4dc;--text2:#7c8494;--accent:#00b8e6;--accent-dim:rgba(0,184,230,.15)}
body{font-family:'Segoe UI',system-ui,sans-serif;background:var(--bg);color:var(--text);height:100vh;overflow:hidden;display:flex;flex-direction:column}
.topbar{height:40px;background:var(--panel-bg);border-bottom:1px solid var(--border);display:flex;align-items:center;padding:0 16px;gap:16px;flex-shrink:0}
.topbar .logo{font-weight:700;font-size:14px;color:var(--accent);letter-spacing:1px}
.topbar .sep{width:1px;height:20px;background:var(--border)}
.topbar nav{display:flex;gap:4px}
.topbar nav button{background:none;border:none;color:var(--text2);font-size:12px;padding:4px 10px;border-radius:4px;cursor:pointer}
.topbar nav button.active{background:var(--accent-dim);color:var(--accent)}
.topbar nav button:hover{color:var(--text)}
.main{flex:1;display:flex;overflow:hidden}
.panel{width:var(--panel-w);background:var(--panel-bg);border-right:1px solid var(--border);display:flex;flex-direction:column;overflow-y:auto;flex-shrink:0}
.panel-section{border-bottom:1px solid var(--border)}
.panel-header{display:flex;align-items:center;justify-content:space-between;padding:10px 16px;font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.8px;color:var(--text2);cursor:pointer;user-select:none}
.panel-header:hover{color:var(--text)}
.panel-header .chevron{width:0;height:0;border-left:4px solid transparent;border-right:4px solid transparent;border-top:5px solid var(--text2);transition:transform .2s}
.panel-section.collapsed .chevron{transform:rotate(-90deg)}
.panel-section.collapsed .panel-body{display:none}
.panel-body{padding:0 16px 14px}
.ctrl-row{display:flex;align-items:center;justify-content:space-between;margin-bottom:10px}
.ctrl-label{font-size:12px;color:var(--text2)}
.ctrl-value{font-size:12px;color:var(--text);font-variant-numeric:tabular-nums;min-width:40px;text-align:right}
input[type=range]{-webkit-appearance:none;width:100%;height:4px;background:#2a2e38;border-radius:2px;margin:6px 0}
input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:14px;height:14px;background:var(--accent);border-radius:50%;cursor:pointer}
.toggle-row{display:flex;align-items:center;gap:8px;margin-bottom:8px}
.toggle{width:36px;height:20px;background:#2a2e38;border-radius:10px;position:relative;cursor:pointer;transition:background .2s}
.toggle.on{background:var(--accent)}
.toggle::after{content:'';position:absolute;width:16px;height:16px;background:#fff;border-radius:50%;top:2px;left:2px;transition:left .2s}
.toggle.on::after{left:18px}
.toggle-label{font-size:12px}
.preset-group{display:flex;gap:6px}
.preset-btn{flex:1;padding:6px 0;font-size:11px;font-weight:600;border:1px solid var(--border);border-radius:4px;background:transparent;color:var(--text2);cursor:pointer;text-align:center}
.preset-btn.active{border-color:var(--accent);color:var(--accent);background:var(--accent-dim)}
.preset-btn:hover{border-color:var(--accent);color:var(--text)}
.canvas-wrap{flex:1;position:relative;background:#0a0b0e;display:flex;align-items:center;justify-content:center}
canvas#renderCanvas{width:100%;height:100%;background:radial-gradient(ellipse at center,#1a1c25 0%,#0a0b0e 100%)}
.canvas-overlay{position:absolute;top:12px;right:12px;display:flex;gap:6px}
.canvas-overlay button{width:32px;height:32px;border-radius:6px;background:rgba(24,27,34,.85);border:1px solid var(--border);color:var(--text2);font-size:14px;cursor:pointer;display:flex;align-items:center;justify-content:center}
.canvas-overlay button:hover{color:var(--text);border-color:var(--accent)}
.canvas-hint{position:absolute;bottom:12px;left:50%;transform:translateX(-50%);font-size:11px;color:var(--text2);opacity:.6;pointer-events:none}
.bottombar{height:var(--bar-h);background:var(--panel-bg);border-top:1px solid var(--border);display:flex;align-items:center;padding:0 20px;gap:24px;flex-shrink:0}
.stat{display:flex;align-items:center;gap:6px}
.stat-label{font-size:11px;color:var(--text2)}
.stat-value{font-size:12px;font-weight:600;font-variant-numeric:tabular-nums}
.stat-value.fps{color:#00e676}
.stat-value.samples{color:var(--accent)}
.stat-value.mem{color:#ffd740}
.progress-wrap{flex:1;display:flex;align-items:center;gap:10px}
.progress-bar{flex:1;height:6px;background:#1e2128;border-radius:3px;overflow:hidden}
.progress-fill{height:100%;width:0%;border-radius:3px;background:linear-gradient(90deg,#00b8e6,#00e676);transition:width .3s ease}
.progress-text{font-size:11px;color:var(--text2);min-width:80px;text-align:right}
.bottombar .sep{width:1px;height:24px;background:var(--border)}
.mobile-toggle{display:none}
@media(max-width:768px){
  .panel{display:none}
  .panel.mobile-open{display:flex;position:fixed;top:40px;left:0;bottom:48px;width:280px;z-index:100;box-shadow:4px 0 20px rgba(0,0,0,.5)}
  .mobile-toggle{display:block}
  .bottombar{gap:12px;padding:0 12px}
  .bottombar .sep{display:none}
  .stat-label{display:none}
}
</style>
</head>
<body>
<div class="topbar">
  <button class="mobile-toggle" onclick="document.querySelector('.panel').classList.toggle('mobile-open')">&#9776;</button>
  <span class="logo">RAYTRACER</span>
  <div class="sep"></div>
  <nav>
    <button class="active">Scene</button>
    <button>Material</button>
    <button>Camera</button>
    <button>Render</button>
  </nav>
</div>
<div class="main">
  <aside class="panel">
    <div class="panel-section">
      <div class="panel-header" onclick="this.parentElement.classList.toggle('collapsed')"><span>Scene Objects</span><div class="chevron"></div></div>
      <div class="panel-body">
        <div class="toggle-row"><div class="toggle on" onclick="this.classList.toggle('on')"></div><span class="toggle-label">Room Walls</span></div>
        <div class="toggle-row"><div class="toggle on" onclick="this.classList.toggle('on')"></div><span class="toggle-label">Diamond</span></div>
        <div class="toggle-row"><div class="toggle on" onclick="this.classList.toggle('on')"></div><span class="toggle-label">Metal Sphere</span></div>
        <div class="toggle-row"><div class="toggle on" onclick="this.classList.toggle('on')"></div><span class="toggle-label">Glass Sphere</span></div>
        <div class="toggle-row"><div class="toggle on" onclick="this.classList.toggle('on')"></div><span class="toggle-label">Red Cube</span></div>
      </div>
    </div>
    <div class="panel-section">
      <div class="panel-header" onclick="this.parentElement.classList.toggle('collapsed')"><span>Material</span><div class="chevron"></div></div>
      <div class="panel-body">
        <div class="ctrl-row"><span class="ctrl-label">Roughness</span><span class="ctrl-value">0.20</span></div>
        <input type="range" min="0" max="100" value="20">
        <div class="ctrl-row"><span class="ctrl-label">Metallic</span><span class="ctrl-value">1.00</span></div>
        <input type="range" min="0" max="100" value="100">
        <div class="ctrl-row"><span class="ctrl-label">IOR</span><span class="ctrl-value">1.45</span></div>
        <input type="range" min="100" max="300" value="145">
        <div class="ctrl-row"><span class="ctrl-label">Transmission</span><span class="ctrl-value">0.00</span></div>
        <input type="range" min="0" max="100" value="0">
      </div>
    </div>
    <div class="panel-section">
      <div class="panel-header" onclick="this.parentElement.classList.toggle('collapsed')"><span>Camera</span><div class="chevron"></div></div>
      <div class="panel-body">
        <div class="ctrl-row"><span class="ctrl-label">FOV</span><span class="ctrl-value">60</span></div>
        <input type="range" min="20" max="120" value="60">
        <div class="ctrl-row"><span class="ctrl-label">Distance</span><span class="ctrl-value">8.2</span></div>
        <input type="range" min="40" max="120" value="82">
        <div class="ctrl-row"><span class="ctrl-label">Aperture</span><span class="ctrl-value">0.00</span></div>
        <input type="range" min="0" max="100" value="0">
      </div>
    </div>
    <div class="panel-section">
      <div class="panel-header" onclick="this.parentElement.classList.toggle('collapsed')"><span>Render Settings</span><div class="chevron"></div></div>
      <div class="panel-body">
        <div class="ctrl-row"><span class="ctrl-label">Quality Preset</span></div>
        <div class="preset-group">
          <button class="preset-btn" onclick="setPreset(this)">Fast</button>
          <button class="preset-btn active" onclick="setPreset(this)">Balanced</button>
          <button class="preset-btn" onclick="setPreset(this)">Quality</button>
        </div>
        <div style="height:10px"></div>
        <div class="ctrl-row"><span class="ctrl-label">Bounces</span><span class="ctrl-value">5</span></div>
        <input type="range" min="1" max="16" value="5">
        <div class="ctrl-row"><span class="ctrl-label">Sample Speed</span><span class="ctrl-value">1.0x</span></div>
        <input type="range" min="1" max="30" value="10">
        <div class="ctrl-row"><span class="ctrl-label">Exposure</span><span class="ctrl-value">1.0</span></div>
        <input type="range" min="10" max="300" value="100">
      </div>
    </div>
    <div class="panel-section">
      <div class="panel-header" onclick="this.parentElement.classList.toggle('collapsed')"><span>Lighting</span><div class="chevron"></div></div>
      <div class="panel-body">
        <div class="ctrl-row"><span class="ctrl-label">Intensity</span><span class="ctrl-value">1.0x</span></div>
        <input type="range" min="0" max="300" value="100">
        <div class="toggle-row"><div class="toggle on" onclick="this.classList.toggle('on')"></div><span class="toggle-label">Warm Side Light</span></div>
        <div class="toggle-row"><div class="toggle on" onclick="this.classList.toggle('on')"></div><span class="toggle-label">Cool Side Light</span></div>
      </div>
    </div>
  </aside>
  <div class="canvas-wrap">
    <canvas id="renderCanvas"></canvas>
    <div class="canvas-overlay">
      <button title="Fullscreen">&#x26F6;</button>
      <button title="Screenshot">&#x1F4F7;</button>
      <button title="Reset Camera">&#x21BA;</button>
    </div>
    <div class="canvas-hint">Drag to rotate &middot; Scroll to zoom</div>
  </div>
</div>
<div class="bottombar">
  <div class="stat"><span class="stat-label">FPS</span><span class="stat-value fps" id="fpsVal">60</span></div>
  <div class="sep"></div>
  <div class="stat"><span class="stat-label">Samples</span><span class="stat-value samples" id="sampleVal">128 / 256</span></div>
  <div class="sep"></div>
  <div class="stat"><span class="stat-label">Resolution</span><span class="stat-value" style="color:var(--text)">1920 x 1080</span></div>
  <div class="sep"></div>
  <div class="progress-wrap">
    <div class="progress-bar"><div class="progress-fill" id="progressFill"></div></div>
    <span class="progress-text" id="progressText">50% - ~3s</span>
  </div>
  <div class="sep"></div>
  <div class="stat"><span class="stat-label">GPU</span><span class="stat-value mem" id="memVal">124 MB</span></div>
</div>
<script>
function setPreset(el){el.parentElement.querySelectorAll('.preset-btn').forEach(b=>b.classList.remove('active'));el.classList.add('active')}
document.querySelectorAll('input[type=range]').forEach(s=>{
  s.addEventListener('input',()=>{
    const row=s.previousElementSibling;if(!row)return;
    const val=row.querySelector('.ctrl-value');if(!val)return;
    const v=parseInt(s.value),lbl=row.querySelector('.ctrl-label')?.textContent||'';
    if(lbl.includes('FOV'))val.textContent=v;
    else if(lbl.includes('Roughness')||lbl.includes('Metallic')||lbl.includes('Transmission'))val.textContent=(v/100).toFixed(2);
    else if(lbl.includes('IOR'))val.textContent=(v/100).toFixed(2);
    else if(lbl.includes('Bounce'))val.textContent=v;
    else if(lbl.includes('Sample'))val.textContent=(v/10).toFixed(1)+'x';
    else if(lbl.includes('Exposure')||lbl.includes('Intensity'))val.textContent=(v/100).toFixed(1)+'x';
    else val.textContent=v;
  });
});
let prog=0;
setInterval(()=>{
  prog=(prog+0.4)%101;
  document.getElementById('progressFill').style.width=prog+'%';
  document.getElementById('sampleVal').textContent=Math.floor(prog*2.56)+' / 256';
  document.getElementById('progressText').textContent=Math.floor(prog)+'% - '+(prog<100?'~'+Math.ceil((100-prog)*.06)+'s':'done');
  document.getElementById('fpsVal').textContent=(55+Math.random()*10|0);
},200);
document.querySelectorAll('.topbar nav button').forEach(btn=>{btn.addEventListener('click',()=>{document.querySelectorAll('.topbar nav button').forEach(b=>b.classList.remove('active'));btn.classList.add('active')})});
</script>
</body>
</html>''')

print("Done with demo1")
