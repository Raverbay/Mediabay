// The bay: one shader draws sky, headlands and water for any height of the sun, calm or storm. Real sun over Cagliari, no libraries.
(() => {
  const canvas = document.getElementById('bay'); if (!canvas) return; const gl = canvas.getContext('webgl', { antialias: false, alpha: false, powerPreference: 'high-performance' }); if (!gl) return;
  const still = matchMedia('(prefers-reduced-motion:reduce)').matches;
  const FRAG = `precision highp float;
uniform vec2 R;uniform float T,D,H,B,S,Y,A,L,E;uniform vec3 W[6];uniform vec2 M;
float h1(float n){return fract(sin(n*127.1)*43758.5453);}
float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n1(float x){float i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(h1(i),h1(i+1.),f);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
float ridge(float x,float s){return n1(x*2.3+s)*.5+n1(x*5.7+s*2.)*.27+n1(x*13.+s*3.)*.13+n1(x*31.+s)*.06+n1(x*71.+s)*.03;}
const float SUN=.13;
vec3 sky(vec3 d,float px){float a=atan(d.x,d.z)*S,e=max(d.y,0.);
 vec3 zen=mix(mix(vec3(.010,.034,.060),vec3(.045,.17,.225),D),vec3(.050,.205,.330),Y),mid=mix(mix(vec3(.022,.080,.115),vec3(.23,.43,.47),D),vec3(.17,.42,.55),Y),low=mix(mix(vec3(.060,.130,.155),vec3(.98,.70,.46),D),vec3(.60,.76,.79),Y);
 float gr=dot(mid,vec3(.33));zen=mix(zen,vec3(gr*.34,gr*.38,gr*.42),A*.8);mid=mix(mid,vec3(gr*.55,gr*.60,gr*.64),A*.8);low=mix(low,vec3(gr*.95,gr,gr*1.02),A*.72);
 vec3 c=mix(mid,zen,smoothstep(.05,.42,e));c=mix(low,c,smoothstep(0.,.17+.05*D,e));
 float g=length(vec2((a-SUN)*.62,(e-E)*1.7)),k0=(1.-A*.8);c+=mix(mix(vec3(.03,.035,.03),vec3(1.,.55,.22),D),vec3(.55,.52,.42),Y)*exp(-g*7.5)*(.35+.75*D)*k0;c+=mix(vec3(1.,.83,.55),vec3(1.),Y)*exp(-g*30.)*D*D*(.9+Y*1.6)*k0;
 if(D<.5){vec2 q=vec2(a*90.,e*110.),i=floor(q);float st=h2(i);c+=vec3(.75,.85,1.)*step(.972,st)*smoothstep(.34,.0,length(fract(q)-.5))*(.35+.65*h2(i+7.))*(1.-D*2.)*(1.-A)*smoothstep(.06,.25,e)*.8;}
 float cl=n2(vec2(a*3.2+T*.004*(1.+A*7.),e*34.))*.6+n2(vec2(a*8.+T*.006*(1.+A*7.),e*70.))*.4;cl=smoothstep(.5-A*.3,.85-A*.2,cl)*smoothstep(.015,.06,e)*mix(smoothstep(.34,.1,e),1.,A);vec3 cc=mix(mix(vec3(.05,.085,.10),vec3(1.,.66,.45),D),vec3(.86,.92,.93),Y);cc=mix(cc,vec3(gr*.42,gr*.46,gr*.50),A);c=mix(c,cc*(.75+.5*exp(-g*4.)*k0),cl*mix(.42,.75,A));
 float side=abs(a+.02);
 for(int i=0;i<4;i++){float k=float(i),open=.10+k*.085;float r=ridge(a*(1.05+k*.12),11.+k*17.);
  float y=smoothstep(open,open+.62-k*.05,side)*(.155-k*.012)*(.45+r*1.05)+smoothstep(open-.03,open+.05,side)*.008;
  if(i==1)y+=.042*exp(-pow((a-.47)*17.,2.))+.050*exp(-pow((a-.585)*15.,2.));
  if(i==0)y=.030*(.5+r)*smoothstep(.02,.2,side)+.004;
  vec3 far=mix(mix(vec3(.040,.088,.110),vec3(.62,.50,.43),D),vec3(.33,.50,.56),Y),near=mix(mix(vec3(.006,.022,.032),vec3(.030,.095,.115),D),vec3(.055,.150,.150),Y);far*=1.-A*.5;
  vec3 m=mix(far,near,pow((k+.15)/3.15,.62));m=mix(m,mix(far,low,.35),exp(-e*46.)*(.55-.13*k));
  c=mix(c,m,smoothstep(y+px,y-px,e)*smoothstep(-px*.9,px*.4+.0001,y)); }
 float cell=floor(a*46.),q=h1(cell+3.),x=(cell+.2+.6*h1(cell+9.))/46.,ly=.0035+.011*h1(cell+21.)*smoothstep(.25,.7,abs(x));
 if(abs(x+.02)>.27&&q>.42){float d2=length(vec2((a-x)/S,(e-ly)*1.1));c+=vec3(1.,.72,.40)*(exp(-d2*1500.)*1.5+exp(-d2*230.)*.13)*(1.-.62*D)*(1.-Y)*L*(.6+.4*h1(cell+5.))*smoothstep(0.,.18,fract(a*46.))*smoothstep(1.,.82,fract(a*46.));}
 float bp=.5+.5*cos(T*1.15);bp=pow(bp,7.)*.9+.1;float bd=length(vec2((a-B)/S,e-.0225));c+=vec3(.70,1.,.09)*(exp(-bd*900.)*2.6+exp(-bd*105.)*.42*bp)*(.35+bp)*L*(1.-.8*Y);
 return c;}
vec2 wave(vec2 p,float t,float z){vec2 g=vec2(0.);float A=1.,f=.16;mat2 m=mat2(.80,.60,-.60,.80);vec2 q=p;
 for(int i=0;i<6;i++){float w=smoothstep(3.6,.7,f*z*.034);if(w>0.){vec2 u=q*f+vec2(t*.35,t*.22)*(1.+float(i)*.25);float e=.06;float a=n2(u);g+=vec2(n2(u+vec2(e,0))-a,n2(u+vec2(0,e))-a)/e*A*w;}q=m*q+7.3;f*=1.93;A*=.80;}return g;}
void main(){vec2 p=(gl_FragCoord.xy-vec2(.5*R.x,H*R.y))/R.y;p+=M*vec2(.012,.006);float asp=R.x/R.y,F=asp>1.?1.02:1.25;vec3 d=normalize(vec3(p,F));float px=.75/R.y;vec3 c;
 if(d.y>0.)c=sky(d,px);else{float z=2.6/max(-d.y,.0004);vec2 q=d.xz*z;float zz=min(z,900.);vec2 g=wave(q*(1.-A*.35),T*(1.+A*1.3),zz)*(.046+A*.085);
  for(int i=0;i<6;i++){vec3 w=W[i];if(w.z>0.&&w.z<9.){vec2 v=q-w.xy;float l=length(v),s=l-w.z*1.55;g+=v/max(l,.05)*cos(s*5.2)*exp(-s*s*1.1)*exp(-w.z*.42)*.20;}}
  g*=mix(1.,.30,smoothstep(20.,400.,zz));vec3 n=normalize(vec3(-g.x,1.,-g.y));vec3 r=reflect(d,n);r.y=abs(r.y)+.0008;r=normalize(r);float f=.03+.97*pow(1.-max(dot(n,-d),0.),4.2);
  vec3 deep=mix(mix(vec3(.004,.020,.030),vec3(.014,.085,.105),D),vec3(.015,.165,.200),Y)*(1.-A*.45);c=mix(deep,sky(r,.022+.03*smoothstep(60.,8.,zz)),clamp(f,0.,1.));
  c=mix(c,mix(mix(vec3(.05,.09,.105),vec3(.82,.62,.46),D),vec3(.46,.64,.68),Y)*(1.-A*.45),smoothstep(150.,2600.,z)*.34);}
 c=1.-exp(-c*1.28);c=pow(c,vec3(.94));vec2 v=gl_FragCoord.xy/R-.5;c*=1.-dot(v,v)*.42;c+=(h2(gl_FragCoord.xy+fract(T)*61.)-.5)/170.;gl_FragColor=vec4(c,1.);}`;
  const sh = (t, s) => { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) { console.error(gl.getShaderInfoLog(o)); return null; } return o; }, v = sh(gl.VERTEX_SHADER, 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}'), f = sh(gl.FRAGMENT_SHADER, FRAG); if (!v || !f) return;
  const P = gl.createProgram(); gl.attachShader(P, v); gl.attachShader(P, f); gl.linkProgram(P); if (!gl.getProgramParameter(P, gl.LINK_STATUS)) return; gl.useProgram(P); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.bindAttribLocation(P, 0, 'a'); const al = gl.getAttribLocation(P, 'a'); gl.enableVertexAttribArray(al); gl.vertexAttribPointer(al, 2, gl.FLOAT, false, 0, 0);
  const U = {}; for (const n of ['R', 'T', 'D', 'H', 'B', 'W', 'M', 'S', 'Y', 'A', 'L', 'E']) U[n] = gl.getUniformLocation(P, n);
  const rip = Array.from({ length: 6 }, () => [0, 0, -1]); let next = 0, sun = -6, goal = sun, storm = 0, gale = 0, lamps = 1, glow = 1, hz = 0, hgoal = 0, ratio = Math.min(devicePixelRatio, 1.5), slow = 0, n = 0, T = 40, last = 0, dirty = true; const mouse = [0, 0, 0, 0];
  const size = () => { const w = Math.round(canvas.clientWidth * ratio), h = Math.round(canvas.clientHeight * ratio); if (w !== canvas.width || h !== canvas.height) { canvas.width = w; canvas.height = h; gl.viewport(0, 0, w, h); dirty = true; } }; addEventListener('resize', () => { size(); window.Bay?.horizon(); }); size();
  addEventListener('pointermove', e => { if (e.pointerType === 'mouse') { mouse[0] = e.clientX / innerWidth - .5; mouse[1] = .5 - e.clientY / innerHeight; } }, { passive: true });
  const sm = (a, b, x) => (x = Math.min(1, Math.max(0, (x - a) / (b - a))), x * x * (3 - 2 * x));
  // height of the sun over Cagliari (39.22 N, 9.12 E), in degrees
  const height = d => { const n = (d - Date.UTC(2000, 0, 1, 12)) / 864e5, r = Math.PI / 180, g = (357.529 + .98560028 * n) * r, q = 280.459 + .98564736 * n, l = (q + 1.915 * Math.sin(g) + .02 * Math.sin(2 * g)) * r, o = 23.439 * r, ra = Math.atan2(Math.cos(o) * Math.sin(l), Math.cos(l)), de = Math.asin(Math.sin(o) * Math.sin(l)), h = ((18.697374558 + 24.06570982441908 * n) % 24 * 15 + 9.12) * r - ra; return Math.asin(Math.sin(39.22 * r) * Math.sin(de) + Math.cos(39.22 * r) * Math.cos(de) * Math.cos(h)) / r; };
  const draw = () => { const tall = canvas.width < canvas.height, D = sm(-9.5, 1.5, sun), Y = sm(5, 24, sun); gl.uniform2f(U.R, canvas.width, canvas.height); gl.uniform1f(U.T, T); gl.uniform1f(U.D, D); gl.uniform1f(U.Y, Y); gl.uniform1f(U.A, gale); gl.uniform1f(U.L, glow); gl.uniform1f(U.E, Math.max(-.02, Math.min(.75, sun * .021 - .02))); gl.uniform1f(U.H, hz); gl.uniform1f(U.S, tall ? 2.05 : 1); gl.uniform1f(U.B, tall ? .33 : .245); gl.uniform3fv(U.W, rip.flat()); gl.uniform2f(U.M, still ? 0 : mouse[2], still ? 0 : mouse[3]); gl.drawArrays(gl.TRIANGLES, 0, 3); };
  const base = () => +getComputedStyle(canvas).getPropertyValue('--horizon') || .46; hz = hgoal = base();
  window.Bay = { canvas, height, sun(k) { goal = k; dirty = true; }, now: () => sun, storm(k) { gale = still ? k : gale; storm = k; dirty = true; }, gale: () => gale, lights(k) { lamps = k; if (still) glow = k; dirty = true; }, horizon(k) { hgoal = k ?? base(); if (still) hz = hgoal; dirty = true; }, draw,
    ripple(x = Math.random() * 7 - 3.5, z = 7 + Math.random() * 8) { if (!still) rip[next++ % 6] = [x, z, .01]; }, jump(k) { if (k != null) goal = k; sun = goal; hz = hgoal; gale = storm; glow = lamps; dirty = true; } };
  const frame = now => { requestAnimationFrame(frame); if (document.hidden) { last = now; return; } const raw = (now - last) / 1000, dt = Math.min(.05, raw); last = now; if (still && !dirty) return; dirty = false; if (++n > 30 && raw < .4) { slow += (raw - slow) * .06; if (slow > .027 && ratio > .6 && n % 40 === 0) { ratio = Math.max(.55, ratio * .82); size(); } }
    if (!still) T += dt; { const e = still ? 1 : 1 - Math.exp(-dt * 1.7); sun += (goal - sun) * e; gale += (storm - gale) * e * .7; glow += (lamps - glow) * e * 1.6; hz += (hgoal - hz) * e; } mouse[2] += (mouse[0] - mouse[2]) * dt * 2; mouse[3] += (mouse[1] - mouse[3]) * dt * 2; for (const r of rip) if (r[2] > 0) { r[2] += dt; if (r[2] > 9) r[2] = -1; }
    draw(); if (n === 2) document.documentElement.classList.add('live'); };
  requestAnimationFrame(t => { last = t; frame(t); });
})();
