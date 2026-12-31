"""Run with python3 clock.py and open http://localhost:8765."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import math
import random
import json
import gzip

pi = math.pi
tau = math.tau
rng = random.Random(77)
parts = []

def layer(name, birth, height, spread, x=0, y=0, motion=0):
    global points
    points = []
    parts.append(dict(name=name, birth=birth, z=height, spread=spread,
                      x=x, y=y, motion=motion, points=points))

def dot(x, y, color, light=1, depth=0):
    points.extend((round(x, 2), round(y, 2), color,
                   round(light*rng.uniform(.55, 1.25), 2), round(depth, 1)))

def polar(angle, radius, color, light=1, depth=0):
    dot(math.sin(angle)*radius, -math.cos(angle)*radius, color, light, depth)

def ring(radius, width, color, light=1, start=0, arc=tau, density=.42, depth=0):
    count = int(radius*arc*width*density)
    for i in range(count):
        polar(start+arc*(i+rng.random())/count, radius+width*rng.uniform(-.5,.5),
              color, light, depth)

def bar(angle, start, end, width, color, light=1, density=.48):
    for _ in range(int((end-start)*width*density)):
        r = rng.uniform(start, end)
        w = width*rng.uniform(-.5,.5)
        dot(r*math.sin(angle)+w*math.cos(angle), -r*math.cos(angle)+w*math.sin(angle), color, light)

def gear(x, y, teeth, birth, height, speed, color, spread):
    r = teeth*3
    layer('gear', birth, height, spread, x, y, speed)
    ring(r-6, 9, color)
    ring(r-11, 1.6, 1, 1.2)
    for i in range(teeth):
        bar(i*tau/teeth, r-3, r+4, 8, color, 1.25)
    for i in range(6):
        bar(i*tau/6, 8, r-10, r*.088, color)
        bar(i*tau/6+.018, 10, r-11, 1.6, 1, 1.2)
    ring(r*.19, 6, color)
    ring(8, 5, 1, 1.3)
    ring(3, 3, 4, 1.6)

gear(-66, -41, 32, -.55, -9, .125, 0, 0)
gear(37, 67, 18, .72, -9, -.125*32/18, 0, -94)
gear(-62, 96, 14, 1.45, -9, -.125*32/14, 1, -150)
gear(111, 16, 12, 2.05, -9, .125*32/12, 0, -60)
gear(45, -68, 22, 2.6, -24, -.18, 2, 64)
gear(-8, -121, 13, 2.9, -4, .24, 0, 94)

def winding_train():
    # Ratchet, reversing wheel and two reduction stages
    for i, (x, y, n, speed) in enumerate([
            (-113, 53, 10, -.40), (-118, 2, 8, .50),
            (93, 96, 9, -.46), (36, 130, 12, .345)]):
        gear(x, y, n, 3.25+i*.22, -17, speed, i%2, -110+i*18)
    layer('ratchet', 4, 0, 49, -66, -41, 'ratchet')
    for i in range(22):
        a = i*tau/22
        for j in range(45):
            t = rng.random()
            polar(a+t*tau/22, rng.uniform(28, 41-8*t), 0, 1.1)
    ring(26, 3, 1)
    for i in range(5):
        bar(i*tau/5, 9, 25, 4, 0)
    ring(6, 6, 4, 2)

def wind_spring():
    layer('spring', 4.55, 4, 124, 87, -83, 'balance')
    for i in range(2350):
        a = i/2350*tau*7
        polar(a, 5+a*1.03+rng.uniform(-.75,.75), 1, 1.05)
    ring(56, 5, 0, 1.4)
    for i in range(3):
        bar(i*tau/3, 4, 56, 3, 0)
        ring(56, 10, 1, 1.2, i*tau/3-.08,.16)
    ring(5, 6, 3)

def escapement():
    # A rotating cage carrying an offset escape wheel and oscillating balance.
    layer('cage', 5.35, 12, 94, 0, 111, 'cage')
    ring(55, 3, 1, 1.4)
    ring(50, 2, 0)
    for i in range(3):
        a = tau*i/3
        bar(a, 6, 55, 5, 0)
        ring(52, 7, 4, 2, a-.075, .15, .9)
    layer('escape', 5.75, 13, 95, 0, 111, 'escape')
    for i in range(15):
        bar(i*tau/15, 12, 19, 3, 1, 1.3)
    ring(11, 3, 0)
    ring(4, 5, 4)
    layer('balance', 6.05, 14, 98, 0, 111, 'oscillate')
    ring(31, 4, 0, 1.3)
    for i in range(12):
        bar(i*tau/12, 29, 37, 3, 1)
    for i in range(950):
        a = i*tau/190
        polar(a, 5+a*.72+rng.random(), 5, 1.35)
    ring(5, 6, 4, 2)

def complications():
    layer('reserve', 6.6, 17, 121, -126, 8)
    ring(40, 3, 0, 1.6)
    ring(33, 2, 1, 1.4, -2.2, 4.4)
    for i in range(21):
        bar(-2.2+.22*i, 22 if i%5==0 else 26, 31, 2.6, 4 if i<5 else 1, 1.6, .95)
    layer('needle', 6.95, 18, 123, -126, 8, 'reserve')
    bar(0, -8, 32, 3.5, 0, 2, 1)
    ring(4, 4, 4, 2)
    layer('sky', 7.35, 17, 137, 124, 8)
    ring(44, 3, 0, 1.5)
    ring(39, 1.6, 1)
    for i in range(24):
        bar(i*tau/24, 32 if i%6==0 else 35, 39, 2.5, 1, 1.7, 1)
    bar(0, 29, 39, 4, 4, 1.7, 1)
    layer('day', 7.55, 18, 138, 124, 8, 'day')
    for i in range(1450):
        polar(rng.random()*tau, math.sqrt(rng.random())*32, 6, .85)
    for i in range(36):
        polar(rng.random()*tau, rng.uniform(12, 31), 5, 2)
    for i in range(450):
        x, y = rng.uniform(-10,10), rng.uniform(-10,10)
        if x*x+y*y < 88:
            dot(x, y-18, 0, 1.5)
            if (x-5)**2+(y+3)**2 > 65:
                dot(x, y+18, 1, 1.8)
    for i in range(12):
        for j in range(8):
            r = rng.uniform(10,13)
            dot(r*math.sin(i*tau/12), r*math.cos(i*tau/12)-18, 0, 1.45)

def automatic_rotor():
    layer('rotor', 8.55, 10, 156, motion='wind')
    for r,w,c,l in [(168,19,2,.7),(179,3,0,1.4),(156,3,0,1.2),(149,2,1,.9)]:
        ring(r,w,c,l,pi-1.24,2.48)
    for i in range(-30,31):
        bar(pi+i*.04,160,176,2,0,1.1)
    for a in [-1.21,1.21,0]:
        bar(pi+a,15,156,7,0,.85)
    ring(24,6,0)

def case():
    layer('back', 9.6, -32, -225)
    for r in range(190,291,6):
        ring(r, 2, 2, .42, density=.22)
    layer('case', 10.1, -7, -172)
    for d in range(-27,30,4):
        ring(294, 3, 2, .55, density=.23, depth=d)
    for i in range(240):
        for j in range(-26,29,2):
            polar(i*tau/240,295+rng.random(),0,.8,j)
    layer('bezel', 11.6, 24, 250)
    for r,w,c,l in [(297,2,0,1),(291,6,0,1.2),(285,2,1,1),(271,3,0,1),(264,1.6,0,.85),(194,2,0,1),(187,5,0,1.3),(182,1.6,1,.9)]:
        ring(r,w,c,l)
    for i in range(180):
        bar(i*tau/180,275,282,3,0,1.1)

def dial():
    layer('dial', 10.8, 19, 196)
    for i in range(60):
        major = i%5 == 0
        bar(i*tau/60, 246 if major else 253, 261, 5 if major else 2, 1, 1.55, .85)
        if major:
            bar(i*tau/60,198,204,4,0,1.5,.8)
    # Roman capitals with separate strokes and serifs
    for i,s in enumerate('XII I II III IV V VI VII VIII IX X XI'.split()):
        a=i*tau/12
        widths=[11 if ch=='I' else 22 for ch in s]
        offset=-sum(widths)/2
        for ch,width in zip(s,widths):
            center=offset+width/2
            offset+=width
            strokes={'I':[(0,0)],'X':[(-9,9),(9,-9)],'V':[(-9,0),(9,0)]}[ch]
            for k,(u,v) in enumerate(strokes):
                for j in range(114 if k==0 else 65):
                    t=rng.random()
                    w=(4.4 if k==0 else 2.1)
                    if j<22:
                        t=j%2+rng.uniform(-.023,.023)
                        w=10
                    x=center+u+(v-u)*t+rng.uniform(-w/2,w/2)
                    y=-242+34*t
                    dot(x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a),1,1.55)

def engraving():
    layer('filigree', 11.7, 23, 224)
    for i in range(8000):
        a = tau*i/8000
        polar(a, 189+4*math.sin(96*a), 1, .75)
        polar(a, 277+5*math.sin(120*a), 0, .62)
    for i in range(12):
        a = (i+.5)*tau/12
        layer('jewel', 12+i*.05, 25, 251, 278*math.sin(a), -278*math.cos(a))
        ring(7, 2, 1, 1.7, density=.8)
        ring(3, 5, 4, 2.2, density=1)
        dot(-2,-2,1,2)

def set_hands():
    for i,length in enumerate([146,211,255]):
        layer('hand', 12.6+i*.24, 32+5*i, 290+i*30, motion=['hour','minute','second'][i])
        for j in range(2200 if i<2 else 730):
            r=rng.uniform(-35 if i<2 else -57,length)
            w=(11-i*3)*(1-abs(r/length)**3) if i<2 else 1
            x=rng.uniform(-w,w)
            dot(x,-r, (1 if abs(x)<.63*w else 0) if i<2 else 3,1.75)
        if i==2:
            ring(6,3,3,1.5)
            for j in range(100):
                dot(rng.uniform(-3,3),rng.uniform(40,57),3,1.8)
    layer('pivot',13.5,48,358)
    ring(15,6,0,1.55)
    ring(9,4,1,1.4)
    ring(4,6,3,1.4)

winding_train()
wind_spring()
escapement()
complications()
automatic_rotor()
case()
dial()
engraving()
set_hands()

root=Path(__file__).parent
model=gzip.compress(json.dumps(parts,separators=(',',':')).encode(), compresslevel=3)
class ClockServer(BaseHTTPRequestHandler):
    def do_GET(self):
        route=self.path.split('?')[0]
        if route=='/':
            body,kind=(root/'index.html').read_bytes(),'text/html; charset=utf-8'
        elif route=='/model':
            body,kind=model,'application/json'
        elif route=='/motion.js':
            body,kind=(root/'motion.js').read_bytes(),'text/javascript'
        elif route=='/clock.py':
            body,kind=Path(__file__).read_bytes(),'text/plain'
        else:
            return self.send_error(404)
        self.send_response(200)
        self.send_header('Content-Type',kind)
        if route=='/model':
            self.send_header('Content-Encoding','gzip')
        self.send_header('Content-Length',str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__=='__main__':
    ThreadingHTTPServer(('127.0.0.1',8765),ClockServer).serve_forever()
