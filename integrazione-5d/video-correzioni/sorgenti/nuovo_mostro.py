import re
NEW = r"""function mostro(x, y, z, s, t, o = {}) { // la Macchia striscia: la base resta sempre a terra, il corpo si schiaccia, si allunga e, quando serve, si alza (o.su)
  const q = o.v === undefined ? 1 : o.v, fa = t * 6.2, sch = Math.sin(fa) * .13 * q, A = 1 + (o.su || 0), sx = s * (1.14 - sch * .8), sy = s * (.92 + sch + Math.sin(t * 2.1) * .03) * (o.alto || 1), sz = s * (1.08 - sch * .5), g = (o.gx || 0) * Math.cos(fa) * .20 * q;
  MAC.visible = true; MAC.position.set(x, .62 * sy - .03, z); MAC.rotation.set(0, o.ry || 0, 0); MAC.scale.set(sx, sy, sz);
  const m = MAC.userData.m, b = m.userData.base, a = m.geometry.attributes.position, al = Y => Y > 0 ? Y * A : Y, st_ = Y => 1 / (1 + .32 * (A - 1) * sm(-.1, .8, Y));
  for (let i = 0; i < a.count; i++) { const X_ = b[i * 3], Y = b[i * 3 + 1], Z = b[i * 3 + 2], f = 1 + .10 * Math.sin(X_ * 4 + t * 2.1) + .08 * Math.sin(Z * 5 - t * 1.8 + Y * 3) + .05 * Math.sin(Y * 8 + t * 3), giu = Y < -.3 ? 1 + (-.3 - Y) * 1.3 : 1, k = f * giu * st_(Y); a.setXYZ(i, X_ * k + g * Math.max(0, Y + .3) * A, Math.max(-.62, al(Y * f)), Z * k); }
  a.needsUpdate = true; m.geometry.computeVertexNormals(); const bl = Math.max(0, 1 - Math.abs(t % 2.7 - .1) / .1);
  MAC.userData.E.userData.o.forEach(e => { const u = e.userData, X_ = u.d * .36, Y = .62, Z = .69, f = 1 + .10 * Math.sin(X_ * 4 + t * 2.1) + .08 * Math.sin(Z * 5 - t * 1.8 + Y * 3) + .05 * Math.sin(Y * 8 + t * 3), k = f * st_(Y); e.position.set(X_ * k + g * (Y + .3) * A, al(Y * f), Z * k); u.p.rotation.set(.12 - .5 * Math.min(1, o.su || 0), (o.gx || 0) * .35 + Math.sin(t * 1.7) * .12, 0); u.l.rotation.x = bl * .95; }); }
"""
def metti(f):
    s=open(f).read();i=s.index('function mostro(');j=s.index('\n',i)+1
    s=s[:i]+NEW+s[j:] if 'striscia: la base' not in s else s
    open(f,'w').write(s)
for f in('/home/user/film2/film2.js','/home/user/film4/base.js','/home/user/film3/base.js'):metti(f)
p='/home/user/film2/film2.js';s=open(p).read()
def r(a,b):
    global s
    assert a in s,a[:50];s=s.replace(a,b)
r("mx = u => mix(21, -1.6, sm(2.2, 6.4, u)), salto = Math.abs(Math.sin(rampa(2.2, 6.4, t) * Math.PI * 3));","KX = [[1.6, 22], [3.0, 11.2], [3.8, 10.4], [4.5, 5.0], [5.2, 4.2], [6.0, -1.2], [7.6, -2.2]], mx = u => { if (u <= KX[0][0]) return 22; for (let i = 1; i < KX.length; i++) if (u < KX[i][0]) return mix(KX[i - 1][1], KX[i][1], sm(KX[i - 1][0], KX[i][0], u) * .7 + .3 * rampa(KX[i - 1][0], KX[i][0], u)); return -2.2; }, salto = [3.4, 4.85, 6.4].reduce((a, c) => Math.max(a, sm(c - .55, c, t) * (1 - sm(c + .15, c + .7, t))), 0);")
r("mostro(mx(t), 1.3 + salto * 2.6, 17.2, 1.9, t, { ry: -.5, rx: -.25 * salto, gx: -1 });","mostro(mx(t), 0, 17.2, 1.9, t, { ry: mix(-.5, -2.7, 0), su: 1.15 * salto, v: 1 - salto, gx: -1 });")
open(p,'w').write(s)
