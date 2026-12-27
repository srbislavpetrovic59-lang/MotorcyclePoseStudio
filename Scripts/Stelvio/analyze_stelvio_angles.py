import numpy as np
from stelvio_transitions import load_stelvio_points

path = r"C:\Vezbe\MotorcyclePoseSim\stelvio_terrain\data\salita-al-passo-dello-stelvio-da-prato.gpx"

p = np.asarray(load_stelvio_points(path))

a = p[282]
b = p[283]
c = p[284]

v1 = b - a
v2 = c - b

angle = np.degrees(np.arctan2(
    np.cross(v1, v2),
    np.dot(v1, v2)
))

print("P282:", a)
print("P283:", b)
print("P284:", c)

print("P282-P283:", np.linalg.norm(v1), "m")
print("P283-P284:", np.linalg.norm(v2), "m")
print("P282-P284:", np.linalg.norm(c-a), "m")
print("Promena pravca:", angle, "stepeni")

print("\nOkolina P283:")

for i in range(279, 287):
    distance = np.linalg.norm(p[i+1] - p[i])

    print(
        f"P{i}-P{i+1}: "
        f"{distance:.3f} m"
    )

print("\nPromene pravca oko P283:")

for i in range(280, 287):
    v1 = p[i] - p[i-1]
    v2 = p[i+1] - p[i]

    cross = v1[0]*v2[1] - v1[1]*v2[0]
    dot = np.dot(v1, v2)

    angle = np.degrees(np.arctan2(cross, dot))

    print(f"P{i}: {angle:+.3f} stepeni")

import matplotlib.pyplot as plt
'''
fig, ax = plt.subplots(figsize=(8, 8))

section = p[279:288]

ax.plot(
    section[:, 0],
    section[:, 1],
    "o-",
    linewidth=2
)

for i in range(279, 288):
    ax.annotate(
        f"P{i}",
        p[i],
        xytext=(6, 6),
        textcoords="offset points"
    )

ax.scatter(
    p[283, 0],
    p[283, 1],
    color="red",
    s=100,
    zorder=5
)

ax.set_aspect("equal")
ax.grid(True)
ax.set_title("Stelvio - okolina P283")

plt.savefig("stelvio_p283.png", dpi=150)
plt.show()
'''
# Rastojanje P282 od prave P284-P285

a = p[284]
b = p[285]
q = p[282]

v = b - a

distance = abs(np.cross(v, q - a)) / np.linalg.norm(v)

print(f"Razmak krakova kod P282: {distance:.3f} m")

import xml.etree.ElementTree as ET
from stelvio_transitions import remove_immediate_backtracks

root = ET.parse(path).getroot()

raw_points = [
    (float(pt.get("lon")), float(pt.get("lat")))
    for pt in root.findall(
        ".//{http://www.topografix.com/GPX/1/1}trkpt"
    )
]

gps_points = remove_immediate_backtracks(raw_points)

lon, lat = gps_points[283]

print(f"\nP283 GPS: {lat:.7f}, {lon:.7f}")

print(
    "Google Maps:",
    f"https://www.google.com/maps/@{lat:.7f},{lon:.7f},19z/data=!3m1!1e3"
)

for i in [282, 283]:
    v = p[i + 1] - p[i]

    angle = np.degrees(
        np.arctan2(v[1], v[0])
    )

    print(
        f"P{i}-P{i+1}: "
        f"pravac = {angle:.6f}°"
    )

turn = np.radians(164.08400126708986)

before = np.linalg.norm(p[283] - p[282])
after = np.linalg.norm(p[284] - p[283])

factor = np.tan(turn / 2)

r_max = min(before, after) / factor

print(f"Faktor tangencije: {factor:.6f}")
print(f"Maksimalni radijus: {r_max:.3f} m")
print(f"Tangencija za R=4.5 m: {4.5 * factor:.3f} m")

R = 4.5
T = R * factor

vin = p[283] - p[282]
vout = p[284] - p[283]

vin = vin / np.linalg.norm(vin)
vout = vout / np.linalg.norm(vout)

T1 = p[283] - T * vin
T2 = p[283] + T * vout

print("\nSerpentina P283, probni R=4.5 m")
print("Ulazna tangencija T1:", T1)
print("Izlazna tangencija T2:", T2)
print("Rastojanje T1-T2:", np.linalg.norm(T2 - T1))

# Centar levog kruznog luka
normal = np.array([-vin[1], vin[0]])
center = T1 + R * normal

# Tacka kruznice najbliza originalnoj P283
direction = p[283] - center
direction /= np.linalg.norm(direction)

arc_apex = center + R * direction

deviation = np.linalg.norm(arc_apex - p[283])

print("\nProvera vrha serpentine P283")
print("Centar kruznice:", center)
print("Novi vrh luka:", arc_apex)
print(f"Udaljenost od originalne P283: {deviation:.3f} m")
print(f"Provera radijusa u T2: {np.linalg.norm(T2-center):.6f} m")

fig, ax = plt.subplots(figsize=(8, 8))

section = p[281:286]

ax.plot(
    section[:, 0],
    section[:, 1],
    "o-",
    label="Originalni GPX"
)

# Kružni luk od T1 do T2, ulevo
start = np.arctan2(
    T1[1] - center[1],
    T1[0] - center[0]
)

angles = start + np.linspace(0, turn, 100)

arc = center + R * np.column_stack((
    np.cos(angles),
    np.sin(angles)
))

ax.plot(
    arc[:, 0],
    arc[:, 1],
    "r-",
    linewidth=3,
    label="Probni luk R=4.5 m"
)

ax.scatter(
    [T1[0], T2[0], center[0]],
    [T1[1], T2[1], center[1]]
)

for i in range(281, 286):
    ax.annotate(f"P{i}", p[i], xytext=(5, 5),
                textcoords="offset points")

ax.set_aspect("equal")
ax.grid(True)
ax.legend()
ax.set_title("P283 - GPX i probni kruzni luk")
'''
plt.savefig("stelvio_p283_arc.png", dpi=150)
plt.show()
'''
apex_tangent = vin + vout
apex_tangent /= np.linalg.norm(apex_tangent)

apex_angle = np.degrees(
    np.arctan2(apex_tangent[1], apex_tangent[0])
)

print(f"Tangenta u P283: {apex_angle:.6f} stepeni")

h = T / 3.0

# Prva Bezierova kriva: T1 -> P283
B0 = T1
B1 = T1 + h * vin
B2 = p[283] - h * apex_tangent
B3 = p[283]

# Druga Bezierova kriva: P283 -> T2
C0 = p[283]
C1 = p[283] + h * apex_tangent
C2 = T2 - h * vout
C3 = T2

print("\nPrva Bezierova kriva:")
for point in (B0, B1, B2, B3):
    print(point)

print("\nDruga Bezierova kriva:")
for point in (C0, C1, C2, C3):
    print(point)

print(f"\nDuzina kontrolne tangente: {h:.3f} m")

from stelvio_transitions import cubic_bezier_point

t_values = np.linspace(0, 1, 100)

curve1 = np.array([
    cubic_bezier_point(B0, B1, B2, B3, t)
    for t in t_values
])

curve2 = np.array([
    cubic_bezier_point(C0, C1, C2, C3, t)
    for t in t_values
])

fig, ax = plt.subplots(figsize=(8, 8))

section = p[281:286]

ax.plot(
    section[:, 0],
    section[:, 1],
    "o-",
    label="Originalni GPX"
)

ax.plot(
    curve1[:, 0],
    curve1[:, 1],
    "r-",
    linewidth=2,
    label="Bezier 1"
)

ax.plot(
    curve2[:, 0],
    curve2[:, 1],
    "g-",
    linewidth=2,
    label="Bezier 2"
)

ax.scatter(
    p[283, 0],
    p[283, 1],
    color="black",
    s=70,
    zorder=5
)

ax.annotate("P283", p[283], xytext=(6, 6),
            textcoords="offset points")

ax.set_aspect("equal")
ax.grid(True)
ax.legend()
ax.set_title("Stelvio P283 - dve Bezierove krive")
'''
plt.savefig("stelvio_p283_bezier.png", dpi=150)
plt.show()
'''
def bezier_curvature(P0, P1, P2, P3, t):
    d1 = 3 * (
        (1-t)**2 * (P1-P0)
        + 2*(1-t)*t * (P2-P1)
        + t**2 * (P3-P2)
    )

    d2 = 6 * (
        (1-t) * (P2-2*P1+P0)
        + t * (P3-2*P2+P1)
    )

    cross = np.cross(d1, d2)
    speed = np.linalg.norm(d1)

    return cross / speed**3


k1 = bezier_curvature(B0, B1, B2, B3, 1.0)
k2 = bezier_curvature(C0, C1, C2, C3, 0.0)

print("\nZakrivljenost u P283:")
print(f"Bezier 1: {k1:.6f} 1/m")
print(f"Bezier 2: {k2:.6f} 1/m")

print(f"Radijus pre P283: {1/abs(k1):.3f} m")
print(f"Radijus posle P283: {1/abs(k2):.3f} m")

k_entry = bezier_curvature(B0, B1, B2, B3, 0.0)
k_exit = bezier_curvature(C0, C1, C2, C3, 1.0)

print("\nZakrivljenost na krajevima serpentine:")
print(f"Ulaz T1: {k_entry:.6f} 1/m")
print(f"Izlaz T2: {k_exit:.6f} 1/m")

print("\nZakrivljenost duz Bezierovih krivih:")

for t in [0.0, 0.25, 0.5, 0.75, 1.0]:
    k1 = bezier_curvature(B0, B1, B2, B3, t)
    k2 = bezier_curvature(C0, C1, C2, C3, t)

    print(
        f"t={t:.2f} | "
        f"Bezier 1: {k1:+.6f} | "
        f"Bezier 2: {k2:+.6f}"
    )

from pyproj import Transformer

transformer = Transformer.from_crs(
    "EPSG:4326",
    "EPSG:32632",
    always_xy=True
)

x1, y1 = transformer.transform(10.500050, 46.539280)
x2, y2 = transformer.transform(10.500127, 46.539236)

dx = x2 - x1
dy = y2 - y1

print(f"Pomeraj X: {dx:.3f} m")
print(f"Pomeraj Y: {dy:.3f} m")
print(f"Ukupno rastojanje: {np.hypot(dx, dy):.3f} m")

print("Nova lokalna tacka:", p[283] + [dx, dy])

S283 = p[283] + np.array([dx, dy])

bezier_points = np.vstack([curve1, curve2])

distance_bezier = np.min(
    np.linalg.norm(bezier_points - S283, axis=1)
)

distance_circle = np.min(
    np.linalg.norm(arc - S283, axis=1)
)

print("\nPoredjenje sa S283:")
print(f"Originalni GPX P283: {np.linalg.norm(p[283]-S283):.3f} m")
print(f"Bezier krive: {distance_bezier:.3f} m")
print(f"Kruzni luk R4.5: {distance_circle:.3f} m")

fig, ax = plt.subplots(figsize=(8, 8))

section = p[281:286]

ax.plot(section[:, 0], section[:, 1],
        "o-", label="Originalni GPX")

ax.plot(curve1[:, 0], curve1[:, 1],
        "r-", linewidth=2, label="Bezier 1")

ax.plot(curve2[:, 0], curve2[:, 1],
        "g-", linewidth=2, label="Bezier 2")

ax.plot(arc[:, 0], arc[:, 1],
        "m--", linewidth=2, label="Kruzni luk R4.5")

ax.scatter(S283[0], S283[1],
           color="orange", s=120,
           marker="*", zorder=10,
           label="S283 - satelitska tacka")

ax.annotate("P283", p[283], xytext=(6, 6),
            textcoords="offset points")

ax.annotate("S283", S283, xytext=(6, -15),
            textcoords="offset points")

ax.set_aspect("equal")
ax.grid(True)
ax.legend()
ax.set_title("Stelvio P283 - poredjenje sa satelitom")
'''
plt.savefig("stelvio_p283_comparison.png", dpi=150)
plt.show()
'''
# Nova satelitska tacka S282
lon_s282 = 10.500113
lat_s282 = 46.539166

x, y = transformer.transform(lon_s282, lat_s282)

S282 = p[283] + np.array([x - x1, y - y1])

def distance_to_segment(q, a, b):
    v = b - a
    t = np.dot(q - a, v) / np.dot(v, v)
    t = np.clip(t, 0.0, 1.0)
    return np.linalg.norm(q - (a + t * v))

print("\nSatelitska tacka S282:")
print("Lokalne koordinate:", S282)

print(
    "Do ulaznog kraka P282-P283:",
    f"{distance_to_segment(S282, p[282], p[283]):.3f} m"
)

print(
    "Do izlaznog kraka P283-P284:",
    f"{distance_to_segment(S282, p[283], p[284]):.3f} m"
)

# Nova ulazna satelitska tacka S282
lon_s282 = 10.500203
lat_s282 = 46.539218

x, y = transformer.transform(lon_s282, lat_s282)

S282 = p[283] + np.array([x - x1, y - y1])

print("\nNova ulazna tacka S282:")
print("Lokalne koordinate:", S282)

print(
    "Do ulaznog kraka:",
    f"{distance_to_segment(S282, p[282], p[283]):.3f} m"
)

print(
    "Do izlaznog kraka:",
    f"{distance_to_segment(S282, p[283], p[284]):.3f} m"
)


S284 = np.array([-6816.47521142, -8787.74097202])

v1 = S283 - S282
v2 = S284 - S283

angle = np.degrees(np.arctan2(
    np.cross(v1, v2),
    np.dot(v1, v2)
))

print("\nGeometrija satelitskih tacaka:")
print(f"S282-S283: {np.linalg.norm(v1):.3f} m")
print(f"S283-S284: {np.linalg.norm(v2):.3f} m")
print(f"Promena pravca: {angle:+.3f} stepeni")

a = np.linalg.norm(S283 - S284)
b = np.linalg.norm(S282 - S284)
c = np.linalg.norm(S282 - S283)

cross = np.cross(S283 - S282, S284 - S282)

R_sat = a * b * c / (2 * abs(cross))

print("\nKruznica kroz tri satelitske tacke:")
print(f"Radijus: {R_sat:.3f} m")
print(f"Precnik: {2 * R_sat:.3f} m")

u = S283 - S282
v = S284 - S282

A = 2 * np.array([u, v])

b = np.array([
    np.dot(u, u),
    np.dot(v, v)
])

center_offset = np.linalg.solve(A, b)

C_sat = S282 + center_offset

print("\nCentar satelitske kruznice:")
print("C_sat:", C_sat)

for name, point in [
    ("S282", S282),
    ("S283", S283),
    ("S284", S284),
]:
    radius = np.linalg.norm(point - C_sat)
    print(f"{name}: R = {radius:.6f} m")

def circle_tangent_angle(point, center):
    radius = point - center

    # Tangenta za kretanje ulevo
    tangent = np.array([-radius[1], radius[0]])

    return np.degrees(
        np.arctan2(tangent[1], tangent[0])
    )

angle_s282 = circle_tangent_angle(S282, C_sat)
angle_s284 = circle_tangent_angle(S284, C_sat)

print("\nTangente satelitske kruznice:")
print(f"S282: {angle_s282:.3f} stepeni")
print(f"S284: {angle_s284:.3f} stepeni")

def distance_to_line(q, a, b):
    v = b - a
    return abs(np.cross(v, q - a)) / np.linalg.norm(v)

d_entry = distance_to_line(C_sat, p[282], p[283])
d_exit = distance_to_line(C_sat, p[283], p[284])

print("\nCentar kruznice prema GPX pravcima:")
print(f"Radijus kruznice: {R_sat:.3f} m")
print(f"Rastojanje do ulaznog pravca: {d_entry:.3f} m")
print(f"Rastojanje do izlaznog pravca: {d_exit:.3f} m")

def projection_parameter(q, a, b):
    v = b - a
    return np.dot(q - a, v) / np.dot(v, v)

t_entry = projection_parameter(
    C_sat, p[282], p[283]
)

t_exit = projection_parameter(
    C_sat, p[283], p[284]
)

print("\nProjekcija centra kruznice:")
print(f"Ulaz P282-P283: t = {t_entry:.6f}")
print(f"Izlaz P283-P284: t = {t_exit:.6f}")

def circle_segment_intersections(a, b, center, radius):
    v = b - a

    t = np.dot(center - a, v) / np.dot(v, v)

    foot = a + t * v
    d = np.linalg.norm(center - foot)

    if d > radius:
        return []

    dt = np.sqrt(radius**2 - d**2) / np.linalg.norm(v)

    return [
        (s, a + s * v)
        for s in (t - dt, t + dt)
        if 0 <= s <= 1
    ]


print("\nPreseci GPX segmenata sa satelitskom kruznicom:")

for name, a, b in [
    ("Ulaz", p[282], p[283]),
    ("Izlaz", p[283], p[284])
]:
    intersections = circle_segment_intersections(
        a, b, C_sat, R_sat
    )

    print(f"\n{name}:")
    for t, point in intersections:
        print(f"t = {t:.6f}, tacka = {point}")

fig, ax = plt.subplots(figsize=(9, 9))

# Originalni GPX
section = p[281:286]
ax.plot(section[:, 0], section[:, 1],
        "o-", label="Originalni GPX")

# Satelitska kruznica
theta = np.linspace(0, 2*np.pi, 361)

circle = C_sat + R_sat * np.column_stack((
    np.cos(theta),
    np.sin(theta)
))

ax.plot(circle[:, 0], circle[:, 1],
        "r-", linewidth=2, label="Satelitska kruznica")

# Tri satelitske tacke
for name, point in [
    ("S282", S282),
    ("S283", S283),
    ("S284", S284)
]:
    ax.scatter(*point, color="green", s=65, zorder=5)
    ax.annotate(name, point, xytext=(6, 6),
                textcoords="offset points")

# Preseci sa GPX segmentima
for a, b in [
    (p[282], p[283]),
    (p[283], p[284])
]:
    for t, point in circle_segment_intersections(
        a, b, C_sat, R_sat
    ):
        ax.scatter(*point, color="orange",
                   marker="x", s=85, zorder=6)

ax.scatter(*C_sat, color="black", marker="+", s=100)

ax.set_aspect("equal")
ax.grid(True)
ax.legend()
ax.set_title("P283 - GPX, satelitska kruznica i preseci")

plt.savefig("stelvio_p283_intersections.png", dpi=150)
'''
plt.show()
'''
def polar_angle(point):
    v = point - C_sat
    return np.degrees(np.arctan2(v[1], v[0])) % 360

a282 = polar_angle(S282)
a283 = polar_angle(S283)
a284 = polar_angle(S284)

sweep = (a284 - a282) % 360

arc_length = R_sat * np.radians(sweep)

print(f"S282: {a282:.3f}°")
print(f"S283: {a283:.3f}°")
print(f"S284: {a284:.3f}°")
print(f"Ugao kruznog luka: {sweep:.3f}°")
print(f"Duzina luka: {arc_length:.3f} m")

# Centralni luk kroz tri satelitske tacke

theta = np.radians(
    np.linspace(a282, a282 + sweep, 150)
)

central_arc = C_sat + R_sat * np.column_stack((
    np.cos(theta),
    np.sin(theta)
))

fig, ax = plt.subplots(figsize=(8, 8))

section = p[281:286]

ax.plot(
    section[:, 0],
    section[:, 1],
    "o-",
    label="Originalni GPX"
)

ax.plot(
    central_arc[:, 0],
    central_arc[:, 1],
    "r-",
    linewidth=3,
    label="Centralni luk"
)

for name, point in [
    ("S282", S282),
    ("S283", S283),
    ("S284", S284)
]:
    ax.scatter(*point, color="green", s=70, zorder=5)
    ax.annotate(name, point, xytext=(6, 6),
                textcoords="offset points")

ax.set_aspect("equal")
ax.grid(True)
ax.legend()
ax.set_title("P283 - centralni luk 202.171 stepeni")
'''
plt.savefig("stelvio_p283_central_arc.png", dpi=150)
plt.show()
'''

# Satelitska tacka na pravom ulaznom kraku
lon_s281 = 10.500401
lat_s281 = 46.539002

x, y = transformer.transform(lon_s281, lat_s281)

S281 = p[283] + np.array([x - x1, y - y1])

# Pravac kretanja od S281 prema S282
v = S282 - S281

distance = np.linalg.norm(v)

angle = np.degrees(
    np.arctan2(v[1], v[0])
)

gpx_angle = 130.853670

difference = (
    (angle - gpx_angle + 180) % 360
) - 180

print("\nStvarni ulazni krak serpentine:")
print("S281:", S281)
print(f"S281-S282: {distance:.3f} m")
print(f"Pravac S281-S282: {angle:.3f} stepeni")
lon_s285 = 10.500260
lat_s285 = 46.538978

x, y = transformer.transform(lon_s285, lat_s285)

S285 = p[283] + np.array([x - x1, y - y1])

v = S285 - S284

angle_exit = np.degrees(
    np.arctan2(v[1], v[0])
)

print("\nSatelitski izlazni krak:")
print("S285:", S285)
print(f"S284-S285: {np.linalg.norm(v):.3f} m")
print(f"Pravac S284-S285: {angle_exit:.3f} stepeni")
print(f"GPX izlaz: {-65.062328:.3f} stepeni")
print(f"Tangenta kruznice: {-37.886:.3f} stepeni")
print(f"GPX pravac: {gpx_angle:.3f} stepeni")
print(f"Razlika: {difference:+.3f} stepeni")

# Medjutacka na izlazu iz serpentine
lon_s284a = 10.500167
lat_s284a = 46.539097

x, y = transformer.transform(lon_s284a, lat_s284a)

S284a = p[283] + np.array([x - x1, y - y1])

v1 = S284a - S284
v2 = S285 - S284a

angle1 = np.degrees(np.arctan2(v1[1], v1[0]))
angle2 = np.degrees(np.arctan2(v2[1], v2[0]))

change = (angle2 - angle1 + 180) % 360 - 180

print("\nIzlaz iz serpentine P283:")
print("S284a:", S284a)
print(f"S284-S284a: {np.linalg.norm(v1):.3f} m")
print(f"S284a-S285: {np.linalg.norm(v2):.3f} m")
print(f"Pravac 1: {angle1:.3f} stepeni")
print(f"Pravac 2: {angle2:.3f} stepeni")
print(f"Promena pravca: {change:+.3f} stepeni")

# Medjutacka u zaobljenju izlaza
lon_s283a = 10.500108
lat_s283a = 46.539213

x, y = transformer.transform(lon_s283a, lat_s283a)

S283a = p[283] + np.array([x - x1, y - y1])

v1 = S283a - S283
v2 = S284 - S283a

angle1 = np.degrees(np.arctan2(v1[1], v1[0]))
angle2 = np.degrees(np.arctan2(v2[1], v2[0]))

change = (angle2 - angle1 + 180) % 360 - 180

print("\nZaobljenje izlaza P283:")
print("S283a:", S283a)
print(f"S283-S283a: {np.linalg.norm(v1):.3f} m")
print(f"S283a-S284: {np.linalg.norm(v2):.3f} m")
print(f"Pravac 1: {angle1:.3f} stepeni")
print(f"Pravac 2: {angle2:.3f} stepeni")
print(f"Promena pravca: {change:+.3f} stepeni")


distance_to_center = np.linalg.norm(S283a - C_sat)

deviation = distance_to_center - R_sat

print("\nProvera satelitske kruznice:")
print(f"R kruznice: {R_sat:.3f} m")
print(f"Rastojanje S283a-centar: {distance_to_center:.3f} m")
print(f"Radijalno odstupanje: {deviation:+.3f} m")

if deviation < 0:
    print("S283a je UNUTAR kruznice")
else:
    print("S283a je IZVAN kruznice")

distance = distance_to_segment(
    S283a,
    S283,
    S284
)

print("\nProvera pravolinijskog dela:")
print(f"S283a do spojnice S283-S284: {distance:.3f} m")
# Korigovano teme serpentine sa satelitskog snimka
lon_s283_new = 10.500168
lat_s283_new = 46.539243

x, y = transformer.transform(
    lon_s283_new, lat_s283_new
)

S283 = p[283] + np.array([x - x1, y - y1])

print("\nKorigovana S283:", S283)
sat_points = np.array([
    S281, S282, S283, S283a, S284, S284a, S285
])

names = [
    "S281", "S282", "S283",
    "S283a", "S284", "S284a", "S285"
]

fig, ax = plt.subplots(figsize=(9, 9))

ax.plot(
    p[281:286, 0],
    p[281:286, 1],
    "o-", label="Originalni GPX"
)

ax.plot(
    sat_points[:, 0],
    sat_points[:, 1],
    "o-", label="Satelitske tacke"
)

ax.plot(
    central_arc[:, 0],
    central_arc[:, 1],
    "r--", label="Probni kruzni luk"
)

for name, point in zip(names, sat_points):
    ax.annotate(name, point, xytext=(6, 6),
                textcoords="offset points")

ax.set_aspect("equal")
ax.grid(True)
ax.legend()
ax.set_title("P283 - satelitska osovina puta")
'''
plt.savefig("stelvio_p283_satellite_path.png", dpi=150)
plt.show()
'''
from scipy.interpolate import CubicSpline

# Rastojanja duz satelitske putanje
ds = np.linalg.norm(np.diff(sat_points, axis=0), axis=1)
s = np.concatenate(([0.0], np.cumsum(ds)))

# Jedinicne tangente na pocetku i kraju
t_start = (sat_points[1] - sat_points[0]) / ds[0]
t_end = (sat_points[-1] - sat_points[-2]) / ds[-1]

# Glatka kubna interpolacija
spline = CubicSpline(
    s,
    sat_points,
    axis=0,
    bc_type=((1, t_start), (1, t_end))
)

smooth = spline(np.linspace(s[0], s[-1], 400))

fig, ax = plt.subplots(figsize=(9, 9))

ax.plot(
    sat_points[:, 0], sat_points[:, 1],
    "o--", label="Satelitske tacke"
)

ax.plot(
    smooth[:, 0], smooth[:, 1],
    "r-", linewidth=2.5,
    label="Glatka interpolacija"
)

for name, point in zip(names, sat_points):
    ax.annotate(name, point, xytext=(6, 6),
                textcoords="offset points")

ax.set_aspect("equal")
ax.grid(True)
ax.legend()
ax.set_title("Stelvio P283 - probna glatka osovina")
'''
plt.savefig("stelvio_p283_smooth.png", dpi=150)
plt.show()
'''
ss = np.linspace(s[0], s[-1], 1000)

d1 = spline(ss, 1)
d2 = spline(ss, 2)

speed = np.linalg.norm(d1, axis=1)

kappa = (
    d1[:, 0] * d2[:, 1]
    - d1[:, 1] * d2[:, 0]
) / speed**3

max_kappa = np.max(np.abs(kappa))

print("\nKorigovana serpentina P283:")
print(f"Najmanji radijus: {1/max_kappa:.3f} m")
print(f"Minimalna zakrivljenost: {np.min(kappa):+.6f} 1/m")
print(f"Maksimalna zakrivljenost: {np.max(kappa):+.6f} 1/m")
print(f"Uzoraka sa negativnom zakrivljenoscu: {np.sum(kappa < -0.002)}")

# Mesto najvece apsolutne zakrivljenosti

i = np.argmax(np.abs(kappa))

point = spline(ss[i])

print("\nNajkriticnije mesto P283:")
print(f"Parametar s: {ss[i]:.3f} m")
print(f"Koordinate: {point}")
print(f"Zakrivljenost: {kappa[i]:+.6f} 1/m")
print(f"Radijus: {1/abs(kappa[i]):.3f} m")

# Najbliza satelitska tacka
distances = np.linalg.norm(
    sat_points - point,
    axis=1
)

j = np.argmin(distances)

print(f"Najbliza tacka: {names[j]}")
print(f"Rastojanje: {distances[j]:.3f} m")


# Provera izvoda splajna u vrhu S283

s283 = s[2]

velocity = spline(s283, 1)
acceleration = spline(s283, 2)

speed283 = np.linalg.norm(velocity)

cross283 = np.cross(velocity, acceleration)

kappa283 = cross283 / speed283**3

print("\nIzvodi splajna u S283:")
print("Prvi izvod:", velocity)
print("Drugi izvod:", acceleration)
print(f"Norma prvog izvoda: {speed283:.6f}")
print(f"Zakrivljenost: {kappa283:+.6f} 1/m")
print(f"Radijus: {1/abs(kappa283):.3f} m")

print("\nPoredjenje izvoda oko vrha serpentine:")

for index, name in [
    (1, "S282"),
    (2, "S283"),
    (3, "S283a"),
]:
    v = spline(s[index], 1)
    a = spline(s[index], 2)

    speed = np.linalg.norm(v)

    k = np.cross(v, a) / speed**3

    print(
        f"{name}: "
        f"|v|={speed:.4f}, "
        f"|a|={np.linalg.norm(a):.4f}, "
        f"kappa={k:+.4f}, "
        f"R={1/abs(k):.3f} m"
    )


fig, ax = plt.subplots(figsize=(10, 5))

ax.plot(ss, kappa, linewidth=2, label="Zakrivljenost")

for i, name in enumerate(names):
    ax.axvline(s[i], color="gray", alpha=0.25)
    ax.annotate(
        name,
        (s[i], 0),
        xytext=(3, 7),
        textcoords="offset points",
        rotation=90
    )

ax.axhline(0, color="black", linewidth=0.8)

ax.set_xlabel("Parametar s (m)")
ax.set_ylabel("Zakrivljenost (1/m)")
ax.set_title("Stelvio P283 - zakrivljenost osovine")
ax.grid(True)
ax.legend()
'''
plt.tight_layout()
plt.savefig("stelvio_p283_curvature.png", dpi=150)
plt.show()
'''
# Kružnica kroz tri tacke oko vrha S283

A = S282
B = S283
C = S283a

ab = np.linalg.norm(B - A)
bc = np.linalg.norm(C - B)
ac = np.linalg.norm(C - A)

cross = np.cross(B - A, C - A)

R_three = ab * bc * ac / (2 * abs(cross))

print("\nGeometrija oko vrha S283:")
print(f"S282-S283: {ab:.3f} m")
print(f"S283-S283a: {bc:.3f} m")
print(f"Radijus kroz tri tacke: {R_three:.3f} m")
print(f"Radijus kubnog splajna u S283: 1.205 m")

# Probna centripetalna parametrizacija

q = np.concatenate((
    [0.0],
    np.cumsum(np.sqrt(ds))
))

spline_c = CubicSpline(
    q,
    sat_points,
    axis=0,
    bc_type=(
        (1, t_start * np.sqrt(ds[0])),
        (1, t_end * np.sqrt(ds[-1]))
    )
)

qq = np.linspace(q[0], q[-1], 1000)

v = spline_c(qq, 1)
a = spline_c(qq, 2)

speed_c = np.linalg.norm(v, axis=1)

kappa_c = (
    v[:, 0] * a[:, 1]
    - v[:, 1] * a[:, 0]
) / speed_c**3

i = np.argmax(np.abs(kappa_c))

print("\nCentripetalna parametrizacija:")
print(f"Najmanji radijus: {1/abs(kappa_c[i]):.3f} m")
print(f"Najveca zakrivljenost: {np.max(kappa_c):+.6f} 1/m")
print(f"Najmanja zakrivljenost: {np.min(kappa_c):+.6f} 1/m")
print(f"Negativnih uzoraka: {np.sum(kappa_c < -0.002)}")

from scipy.interpolate import Akima1DInterpolator

# Akimina interpolacija po duzini poligona
akima = Akima1DInterpolator(
    s,
    sat_points,
    axis=0
)

sa = np.linspace(s[0], s[-1], 1000)

v = akima(sa, 1)
a = akima(sa, 2)

speed_a = np.linalg.norm(v, axis=1)

valid = speed_a > 1e-8

kappa_a = np.full(len(sa), np.nan)

kappa_a[valid] = (
    v[valid, 0] * a[valid, 1]
    - v[valid, 1] * a[valid, 0]
) / speed_a[valid]**3

maximum = np.nanmax(np.abs(kappa_a))

print("\nAkimina interpolacija P283:")
print(f"Najmanji radijus: {1/maximum:.3f} m")
print(f"Maksimalna zakrivljenost: {np.nanmax(kappa_a):+.6f} 1/m")
print(f"Minimalna zakrivljenost: {np.nanmin(kappa_a):+.6f} 1/m")
print(f"Negativnih uzoraka: {np.sum(kappa_a < -0.002)}")

print("\nRadijusi kroz susedne satelitske tacke:")

for i in range(len(sat_points) - 2):
    A, B, C = sat_points[i:i+3]

    ab = np.linalg.norm(B - A)
    bc = np.linalg.norm(C - B)
    ac = np.linalg.norm(C - A)

    cross = np.cross(B - A, C - A)

    if abs(cross) < 1e-10:
        radius = float("inf")
    else:
        radius = ab * bc * ac / (2 * abs(cross))

    print(
        f"{names[i]}-{names[i+1]}-{names[i+2]}: "
        f"R = {radius:.3f} m"
    )

print("\nPromene pravca satelitske putanje:")

for i in range(1, len(sat_points) - 1):
    v1 = sat_points[i] - sat_points[i - 1]
    v2 = sat_points[i + 1] - sat_points[i]

    angle = np.degrees(
        np.arctan2(
            np.cross(v1, v2),
            np.dot(v1, v2)
        )
    )

    print(f"{names[i]}: {angle:+.3f} stepeni")

from scipy.interpolate import splprep, splev

tck, u_fit = splprep(
    sat_points.T,
    s=4.0,
    k=3
)

u_test = np.linspace(0, 1, 1000)

v = np.array(splev(u_test, tck, der=1)).T
a = np.array(splev(u_test, tck, der=2)).T

speed = np.linalg.norm(v, axis=1)

k = (
    v[:, 0] * a[:, 1]
    - v[:, 1] * a[:, 0]
) / speed**3

fitted = np.array(splev(u_fit, tck)).T
errors = np.linalg.norm(fitted - sat_points, axis=1)

print("\nGlatka aproksimacija P283:")
print(f"Najmanji radijus: {1/np.max(np.abs(k)):.3f} m")
print(f"Najveca greska tacaka: {np.max(errors):.3f} m")
print(f"Odstupanje S283: {errors[2]:.3f} m")
print(f"Minimalna zakrivljenost: {np.min(k):+.6f} 1/m")

i_neg = np.argmin(k)

point_neg = np.array(
    splev(u_test[i_neg], tck)
)

distances = np.linalg.norm(
    sat_points - point_neg,
    axis=1
)

j = np.argmin(distances)

print("\nNajveca negativna zakrivljenost:")
print(f"Parametar u: {u_test[i_neg]:.6f}")
print(f"Koordinate: {point_neg}")
print(f"Zakrivljenost: {k[i_neg]:+.6f} 1/m")
print(f"Radijus: {1/abs(k[i_neg]):.3f} m")
print(f"Najbliza satelitska tacka: {names[j]}")
print(f"Rastojanje: {distances[j]:.3f} m")

# Pravac poslednjeg satelitskog segmenta
segment = S285 - S284a

angle_sat = np.degrees(
    np.arctan2(segment[1], segment[0])
)

# Tangenta splajna na kraju
tangent = np.array(
    splev(1.0, tck, der=1)
)

angle_spline = np.degrees(
    np.arctan2(tangent[1], tangent[0])
)

# Najmanja potpisana razlika uglova
delta = (
    (angle_spline - angle_sat + 180) % 360
) - 180

print("\nZavrsna tangenta kod S285:")
print(f"Satelitski pravac: {angle_sat:.3f} stepeni")
print(f"Tangenta splajna: {angle_spline:.3f} stepeni")
print(f"Razlika: {delta:+.3f} stepeni")

# Pravac ulaznog satelitskog segmenta
segment = S282 - S281

angle_sat = np.degrees(
    np.arctan2(segment[1], segment[0])
)

# Tangenta aproksimirane krive na pocetku
tangent = np.array(
    splev(0.0, tck, der=1)
)

angle_spline = np.degrees(
    np.arctan2(tangent[1], tangent[0])
)

delta = (
    (angle_spline - angle_sat + 180) % 360
) - 180

print("\nUlazna tangenta kod S281:")
print(f"Satelitski pravac: {angle_sat:.3f} stepeni")
print(f"Tangenta splajna: {angle_spline:.3f} stepeni")
print(f"Razlika: {delta:+.3f} stepeni")

# Eksperiment: izglađene tacke + fiksne tangente

adjusted = fitted.copy()

adjusted[0] = sat_points[0]
adjusted[-1] = sat_points[-1]

spline_fixed = CubicSpline(
    s,
    adjusted,
    axis=0,
    bc_type=(
        (1, t_start),
        (1, t_end)
    )
)

ss = np.linspace(s[0], s[-1], 1000)

v = spline_fixed(ss, 1)
a = spline_fixed(ss, 2)

speed = np.linalg.norm(v, axis=1)

k_fixed = (
    v[:, 0] * a[:, 1]
    - v[:, 1] * a[:, 0]
) / speed**3

errors = np.linalg.norm(
    adjusted - sat_points,
    axis=1
)

print("\nGlatka kriva sa fiksnim tangentama:")
print(f"Najmanji radijus: {1/np.max(np.abs(k_fixed)):.3f} m")
print(f"Najveca greska tacaka: {np.max(errors):.3f} m")
print(f"Odstupanje S283: {errors[2]:.3f} m")
print(f"Minimalna zakrivljenost: {np.min(k_fixed):+.6f} 1/m")

# Eksperiment: izglađene tacke + fiksne tangente

adjusted = fitted.copy()

adjusted[0] = sat_points[0]
adjusted[-1] = sat_points[-1]

spline_fixed = CubicSpline(
    s,
    adjusted,
    axis=0,
    bc_type=(
        (1, t_start),
        (1, t_end)
    )
)

ss = np.linspace(s[0], s[-1], 1000)

v = spline_fixed(ss, 1)
a = spline_fixed(ss, 2)

speed = np.linalg.norm(v, axis=1)

k_fixed = (
    v[:, 0] * a[:, 1]
    - v[:, 1] * a[:, 0]
) / speed**3

errors = np.linalg.norm(
    adjusted - sat_points,
    axis=1
)

print("\nGlatka kriva sa fiksnim tangentama:")
print(f"Najmanji radijus: {1/np.max(np.abs(k_fixed)):.3f} m")
print(f"Najveca greska tacaka: {np.max(errors):.3f} m")
print(f"Odstupanje S283: {errors[2]:.3f} m")
print(f"Minimalna zakrivljenost: {np.min(k_fixed):+.6f} 1/m")

i_min = np.argmin(k_fixed)
i_max = np.argmax(k_fixed)

negative = np.where(k_fixed < -0.002)[0]

print("\nKontrola zakrivljenosti nove krive:")

print(
    f"Najveca pozitivna: {k_fixed[i_max]:+.6f} 1/m, "
    f"s = {ss[i_max]:.3f} m"
)

print(
    f"Najveca negativna: {k_fixed[i_min]:+.6f} 1/m, "
    f"s = {ss[i_min]:.3f} m"
)

print(f"Negativnih uzoraka: {len(negative)}")

if len(negative):
    print(
        f"Opseg negativnih uzoraka: "
        f"{ss[negative[0]]:.3f} - "
        f"{ss[negative[-1]]:.3f} m"
    )

print(f"Zakrivljenost na ulazu: {k_fixed[0]:+.6f} 1/m")
print(f"Zakrivljenost na izlazu: {k_fixed[-1]:+.6f} 1/m")

negative = np.where(k_fixed < -0.002)[0]

intervals = np.split(
    negative,
    np.where(np.diff(negative) > 1)[0] + 1
)

print("\nIntervali negativne zakrivljenosti:")

for n, interval in enumerate(intervals, 1):
    if len(interval) == 0:
        continue

    start = interval[0]
    end = interval[-1]

    print(
        f"Interval {n}: "
        f"s = {ss[start]:.3f} - {ss[end]:.3f} m"
    )

    print(
        f"  Duzina: {ss[end] - ss[start]:.3f} m"
    )

    print(
        f"  Minimalna zakrivljenost: "
        f"{np.min(k_fixed[interval]):+.6f} 1/m"
    )

# Tangente duz rekonstruisane krive
vel = spline_fixed(ss, 1)

angles = np.unwrap(
    np.arctan2(vel[:, 1], vel[:, 0])
)

print("\nPromene pravca po intervalima:")

for n, interval in enumerate(intervals, 1):
    if len(interval) == 0:
        continue

    start = interval[0]
    end = interval[-1]

    delta = np.degrees(
        angles[end] - angles[start]
    )

    print(
        f"Interval {n}: "
        f"{delta:+.3f} stepeni"
    )

total = np.degrees(angles[-1] - angles[0])

print(f"Ukupno skretanje: {total:+.3f} stepeni")


# Ciglica 112 - vracamo samo S282

trial_points = adjusted.copy()
trial_points[1] = sat_points[1]

trial_spline = CubicSpline(
    s,
    trial_points,
    axis=0,
    bc_type=((1, t_start), (1, t_end))
)

def check_entry(spl):
    v = spl(ss, 1)
    a = spl(ss, 2)

    speed = np.linalg.norm(v, axis=1)

    curvature = (
        v[:, 0] * a[:, 1]
        - v[:, 1] * a[:, 0]
    ) / speed**3

    angles = np.unwrap(
        np.arctan2(v[:, 1], v[:, 0])
    )

    # Sabiramo samo negativne promene pravca
    # na prvih 15 metara.
    dangles = np.diff(angles)
    entry = ss[:-1] < 15.0

    negative_turn = np.degrees(
        np.minimum(dangles[entry], 0).sum()
    )

    return (
        negative_turn,
        1 / np.max(np.abs(curvature))
    )

old_turn, old_radius = check_entry(spline_fixed)
new_turn, new_radius = check_entry(trial_spline)

print("\nProvera vracanja S282:")
print(f"Stari negativni zaokret 0-15 m: {old_turn:+.3f} stepeni")
print(f"Novi negativni zaokret 0-15 m: {new_turn:+.3f} stepeni")
print(f"Stari minimalni radijus: {old_radius:.3f} m")
print(f"Novi minimalni radijus: {new_radius:.3f} m")

print("\nUticaj polozaja S282:")

for alpha in [0.0, 0.25, 0.50, 0.75, 1.0]:

    points = adjusted.copy()

    points[1] = (
        (1 - alpha) * adjusted[1]
        + alpha * sat_points[1]
    )

    spl = CubicSpline(
        s,
        points,
        axis=0,
        bc_type=((1, t_start), (1, t_end))
    )

    negative_turn, radius = check_entry(spl)

    error = np.linalg.norm(
        points[1] - sat_points[1]
    )

    print(
        f"alpha={alpha:.2f} | "
        f"desni zaokret={negative_turn:+.3f}° | "
        f"Rmin={radius:.3f} m | "
        f"greska S282={error:.3f} m"
    )

    print("\nUticaj intenziteta ulazne tangente:")

for factor in [0.50, 0.75, 1.00, 1.25, 1.50]:

    spl = CubicSpline(
        s,
        adjusted,
        axis=0,
        bc_type=(
            (1, t_start * factor),
            (1, t_end)
        )
    )

    negative_turn, radius = check_entry(spl)

    print(
        f"factor={factor:.2f} | "
        f"desni zaokret={negative_turn:+.3f}° | "
        f"Rmin={radius:.3f} m"
    )

    # Ciglica 115 - bocno odstupanje od ulaznog pravca

origin = sat_points[0]
direction = t_start

print("\nOdstupanja od ulaznog pravca S281-S282:")

for index in [1, 2, 3]:
    original = sat_points[index]
    smoothed = adjusted[index]

    def signed_offset(point):
        delta = point - origin
        return (
            direction[0] * delta[1]
            - direction[1] * delta[0]
        )

    print(f"\n{names[index]}:")
    print(
        f"  Satelitska tacka: "
        f"{signed_offset(original):+.3f} m"
    )
    print(
        f"  Izgladjena tacka: "
        f"{signed_offset(smoothed):+.3f} m"
    )

    # Ciglica 116 - projekcija S282 na ulazni pravac

trial_points = adjusted.copy()

normal = np.array([
    -t_start[1],
     t_start[0]
])

offset = np.dot(
    adjusted[1] - sat_points[0],
    normal
)

trial_points[1] = adjusted[1] - offset * normal

trial_spline = CubicSpline(
    s,
    trial_points,
    axis=0,
    bc_type=(
        (1, t_start),
        (1, t_end)
    )
)

old_turn, old_radius = check_entry(spline_fixed)
new_turn, new_radius = check_entry(trial_spline)

error_s282 = np.linalg.norm(
    trial_points[1] - sat_points[1]
)

print("\nProjekcija S282 na ulazni pravac:")
print(f"Poprecna korekcija: {-offset:+.3f} m")
print(f"Stari desni zaokret: {old_turn:+.3f} stepeni")
print(f"Novi desni zaokret: {new_turn:+.3f} stepeni")
print(f"Stari minimalni radijus: {old_radius:.3f} m")
print(f"Novi minimalni radijus: {new_radius:.3f} m")
print(f"Odstupanje S282 od satelita: {error_s282:.3f} m")

v = trial_spline(ss, 1)
a = trial_spline(ss, 2)

speed = np.linalg.norm(v, axis=1)

curvature = (
    v[:, 0] * a[:, 1]
    - v[:, 1] * a[:, 0]
) / speed**3

i = np.argmax(np.abs(curvature))

point = trial_spline(ss[i])

distances = np.linalg.norm(
    sat_points - point,
    axis=1
)

j = np.argmin(distances)

print("\nPolozaj najmanjeg radijusa:")
print(f"s = {ss[i]:.3f} m")
print(f"Radijus = {1/abs(curvature[i]):.3f} m")
print(f"Zakrivljenost = {curvature[i]:+.6f} 1/m")
print(f"Najbliza tacka = {names[j]}")
print(f"Udaljenost = {distances[j]:.3f} m")
from scipy.optimize import least_squares

# Ciglica 118 - optimizacija unutrasnjih tacaka

sample_s = np.linspace(s[0], s[-1], 250)
max_kappa = 1.0 / 3.5

def residuals(x):
    points = sat_points.copy()
    points[1:-1] = x.reshape(-1, 2)

    spl = CubicSpline(
        s,
        points,
        axis=0,
        bc_type=((1, t_start), (1, t_end))
    )

    v = spl(sample_s, 1)
    a = spl(sample_s, 2)

    speed = np.linalg.norm(v, axis=1)

    kappa = (
        v[:, 0] * a[:, 1]
        - v[:, 1] * a[:, 0]
    ) / np.maximum(speed, 1e-8)**3

    position_error = (
        points[1:-1] - sat_points[1:-1]
    ).ravel()

    weight = 120.0 / np.sqrt(len(kappa))

    negative_penalty = (
        weight * np.maximum(-kappa, 0)
    )

    radius_penalty = (
        weight * np.maximum(kappa - max_kappa, 0)
    )

    return np.concatenate((
        position_error,
        negative_penalty,
        radius_penalty
    ))

x0 = adjusted[1:-1].ravel()

reference = sat_points[1:-1].ravel()

result = least_squares(
    residuals,
    x0,
    bounds=(reference - 2.5, reference + 2.5),
    max_nfev=200
)

optimized = sat_points.copy()
optimized[1:-1] = result.x.reshape(-1, 2)

opt_spline = CubicSpline(
    s,
    optimized,
    axis=0,
    bc_type=((1, t_start), (1, t_end))
)

v = opt_spline(sample_s, 1)
a = opt_spline(sample_s, 2)

speed = np.linalg.norm(v, axis=1)

kappa = (
    v[:, 0] * a[:, 1]
    - v[:, 1] * a[:, 0]
) / speed**3

angles = np.unwrap(np.arctan2(v[:, 1], v[:, 0]))

negative_turn = np.degrees(
    np.minimum(np.diff(angles), 0).sum()
)

errors = np.linalg.norm(
    optimized - sat_points,
    axis=1
)

print("\nOptimizovana serpentina P283:")
print(f"Optimizacija uspela: {result.success}")
print(f"Najmanji radijus: {1/np.max(np.abs(kappa)):.3f} m")
print(f"Najveca pozitivna zakrivljenost: {np.max(kappa):+.6f} 1/m")
print(f"Najmanja zakrivljenost: {np.min(kappa):+.6f} 1/m")
print(f"Ukupni desni zaokret: {negative_turn:+.3f} stepeni")
print(f"Najvece odstupanje tacaka: {np.max(errors):.3f} m")

# Ciglica 119 - dijagnostika optimizovane krive

i_max = np.argmax(np.abs(kappa))

print("\nDijagnostika optimizovane krive:")
print(f"Najmanji radijus na s = {sample_s[i_max]:.3f} m")
print(f"Zakrivljenost = {kappa[i_max]:+.6f} 1/m")

negative = np.where(kappa < -0.002)[0]

intervals = np.split(
    negative,
    np.where(np.diff(negative) > 1)[0] + 1
)

for n, interval in enumerate(intervals, 1):
    if len(interval) == 0:
        continue

    start = interval[0]
    end = interval[-1]

    # Promena pravca od prvog do poslednjeg uzorka
    delta = np.degrees(
        angles[end] - angles[start]
    )

    print(f"\nNegativni interval {n}:")
    print(
        f"s = {sample_s[start]:.3f} - "
        f"{sample_s[end]:.3f} m"
    )
    print(f"Promena pravca: {delta:+.3f} stepeni")
    print(
        f"Minimalna zakrivljenost: "
        f"{np.min(kappa[interval]):+.6f} 1/m"
    )

from scipy.optimize import minimize

# Ciglica 120 - eksplicitna ogranicenja zakrivljenosti

check_s = np.linspace(s[0], s[-1], 120)
k_limit = 1.0 / 3.5

def build_candidate(x):
    points = sat_points.copy()
    points[1:-1] = x.reshape(-1, 2)

    return CubicSpline(
        s,
        points,
        axis=0,
        bc_type=((1, t_start), (1, t_end))
    )

def candidate_curvature(x):
    spl = build_candidate(x)

    v = spl(check_s, 1)
    a = spl(check_s, 2)

    speed = np.linalg.norm(v, axis=1)

    kappa = (
        v[:, 0] * a[:, 1]
        - v[:, 1] * a[:, 0]
    ) / np.maximum(speed, 1e-8)**3

    return kappa, speed

def objective(x):
    return np.sum((x - reference)**2)

def constraints(x):
    kappa, speed = candidate_curvature(x)

    return np.concatenate((
        kappa,             # kappa >= 0
        k_limit - kappa,   # kappa <= 1/3.5
        speed - 0.2        # izbegavamo skoro nultu brzinu parametra
    ))

solution = minimize(
    objective,
    result.x.copy(),
    method="SLSQP",
    bounds=list(zip(reference - 2.5, reference + 2.5)),
    constraints=[{
        "type": "ineq",
        "fun": constraints
    }],
    options={
        "maxiter": 300,
        "ftol": 1e-9
    }
)

k_new, speed_new = candidate_curvature(solution.x)

new_points = sat_points.copy()
new_points[1:-1] = solution.x.reshape(-1, 2)

errors_new = np.linalg.norm(
    new_points - sat_points,
    axis=1
)

print("\nOptimizacija sa ogranicenjima:")
print(f"Uspeh: {solution.success}")
print(f"Poruka: {solution.message}")
print(f"Najmanja zakrivljenost: {np.min(k_new):+.6f} 1/m")
print(f"Najveca zakrivljenost: {np.max(k_new):+.6f} 1/m")
print(f"Najmanji radijus: {1/np.max(np.abs(k_new)):.3f} m")
print(f"Najvece odstupanje: {np.max(errors_new):.3f} m")
print(f"Najvece krsenje ogranicenja: {max(0.0, -np.min(constraints(solution.x))):.6f}")

# Ciglica 121 - gusta provera ogranicenja

dense_s = np.unique(np.concatenate((
    np.linspace(s[0], s[-1], 5000),
    s
)))

final_spline = build_candidate(solution.x)

v = final_spline(dense_s, 1)
a = final_spline(dense_s, 2)

speed = np.linalg.norm(v, axis=1)

k_dense = (
    v[:, 0] * a[:, 1]
    - v[:, 1] * a[:, 0]
) / speed**3

angles = np.unwrap(
    np.arctan2(v[:, 1], v[:, 0])
)

negative_turn = np.degrees(
    np.minimum(np.diff(angles), 0).sum()
)

print("\nGusta provera - 5000+ uzoraka:")
print(f"Minimalna zakrivljenost: {np.min(k_dense):+.8f} 1/m")
print(f"Maksimalna zakrivljenost: {np.max(k_dense):+.8f} 1/m")
print(f"Najmanji radijus: {1/np.max(np.abs(k_dense)):.4f} m")
print(f"Ukupni desni zaokret: {negative_turn:+.5f} stepeni")
print(f"Minimalna brzina parametra: {np.min(speed):.6f}")
print(f"Uzoraka sa k < -0.000001: {np.sum(k_dense < -1e-6)}")
print(f"Uzoraka sa k > 1/3.5: {np.sum(k_dense > 1/3.5 + 1e-6)}")# Ciglica 122 - dodatna kontrola na kriticnom mestu

critical_s = dense_s[np.argmax(k_dense)]

print(f"\nKriticno mesto: s = {critical_s:.4f} m")

# Prosirujemo postojecu kontrolnu mrezu
check_s = np.unique(np.append(check_s, critical_s))

solution_refined = minimize(
    objective,
    solution.x.copy(),
    method="SLSQP",
    bounds=list(zip(reference - 2.5, reference + 2.5)),
    constraints=[{
        "type": "ineq",
        "fun": constraints
    }],
    options={
        "maxiter": 300,
        "ftol": 1e-9
    }
)

# Ponovna gusta provera
refined_spline = build_candidate(solution_refined.x)

v = refined_spline(dense_s, 1)
a = refined_spline(dense_s, 2)

speed = np.linalg.norm(v, axis=1)

k_refined = (
    v[:, 0] * a[:, 1]
    - v[:, 1] * a[:, 0]
) / speed**3

print("\nAdaptivna optimizacija:")
print(f"Uspeh: {solution_refined.success}")
print(f"Najmanja zakrivljenost: {np.min(k_refined):+.8f} 1/m")
print(f"Najveca zakrivljenost: {np.max(k_refined):+.8f} 1/m")
print(f"Najmanji radijus: {1/np.max(np.abs(k_refined)):.4f} m")
print(f"Prekoracenja: {np.sum(k_refined > 1/3.5 + 1e-6)}")

# Ciglica 123 - prosirenje kontrolne mreze

violations = dense_s[
    k_refined > k_limit + 1e-6
]

check_s = np.unique(
    np.concatenate((check_s, violations))
)

print(f"\nDodatih kontrolnih mesta: {len(violations)}")
print(f"Ukupno kontrolnih mesta: {len(check_s)}")

solution_123 = minimize(
    objective,
    solution_refined.x.copy(),
    method="SLSQP",
    bounds=list(zip(reference - 2.5, reference + 2.5)),
    constraints=[{
        "type": "ineq",
        "fun": constraints
    }],
    options={
        "maxiter": 500,
        "ftol": 1e-10
    }
)

spl_123 = build_candidate(solution_123.x)

v = spl_123(dense_s, 1)
a = spl_123(dense_s, 2)

speed = np.linalg.norm(v, axis=1)

k_123 = (
    v[:, 0] * a[:, 1]
    - v[:, 1] * a[:, 0]
) / speed**3

print("\nRezultat ciglice 123:")
print(f"Uspeh: {solution_123.success}")
print(f"Najmanja zakrivljenost: {np.min(k_123):+.8f}")
print(f"Najveca zakrivljenost: {np.max(k_123):+.8f}")
print(f"Najmanji radijus: {1/np.max(np.abs(k_123)):.4f} m")
print(f"Prekoracenja: {np.sum(k_123 > k_limit + 1e-6)}")
print(f"Najvece krsenje ogranicenja: {max(0.0, -np.min(constraints(solution_123.x))):.8f}")

# Ciglica 123 - prosirenje kontrolne mreze

violations = dense_s[
    k_refined > k_limit + 1e-6
]

check_s = np.unique(
    np.concatenate((check_s, violations))
)

print(f"\nDodatih kontrolnih mesta: {len(violations)}")
print(f"Ukupno kontrolnih mesta: {len(check_s)}")

solution_123 = minimize(
    objective,
    solution_refined.x.copy(),
    method="SLSQP",
    bounds=list(zip(reference - 2.5, reference + 2.5)),
    constraints=[{
        "type": "ineq",
        "fun": constraints
    }],
    options={
        "maxiter": 500,
        "ftol": 1e-10
    }
)

spl_123 = build_candidate(solution_123.x)

v = spl_123(dense_s, 1)
a = spl_123(dense_s, 2)

speed = np.linalg.norm(v, axis=1)

k_123 = (
    v[:, 0] * a[:, 1]
    - v[:, 1] * a[:, 0]
) / speed**3

print("\nRezultat ciglice 123:")
print(f"Uspeh: {solution_123.success}")
print(f"Najmanja zakrivljenost: {np.min(k_123):+.8f}")
print(f"Najveca zakrivljenost: {np.max(k_123):+.8f}")
print(f"Najmanji radijus: {1/np.max(np.abs(k_123)):.4f} m")
print(f"Prekoracenja: {np.sum(k_123 > k_limit + 1e-6)}")
print(f"Najvece krsenje ogranicenja: {max(0.0, -np.min(constraints(solution_123.x))):.8f}")

# Ciglica 124 - automatsko adaptivno prosirenje mreze

current = solution_123

for iteration in range(1, 7):

    spl = build_candidate(current.x)

    v = spl(dense_s, 1)
    a = spl(dense_s, 2)

    speed = np.linalg.norm(v, axis=1)

    k = (
        v[:, 0] * a[:, 1]
        - v[:, 1] * a[:, 0]
    ) / speed**3

    violations = dense_s[
        (k > k_limit + 1e-6) |
        (k < -1e-6)
    ]

    print(
        f"Iteracija {iteration}: "
        f"Rmin={1/np.max(np.abs(k)):.5f} m, "
        f"prekoracenja={len(violations)}"
    )

    if len(violations) == 0:
        break

    check_s = np.unique(
        np.concatenate((check_s, violations))
    )

    next_solution = minimize(
        objective,
        current.x.copy(),
        method="SLSQP",
        bounds=list(zip(reference - 2.5, reference + 2.5)),
        constraints=[{
            "type": "ineq",
            "fun": constraints
        }],
        options={
            "maxiter": 500,
            "ftol": 1e-10
        }
    )

    if not next_solution.success:
        print("Optimizacija nije uspela:", next_solution.message)
        break

    current = next_solution

# Konacna provera na gustoj mrezi
spl = build_candidate(current.x)
v = spl(dense_s, 1)
a = spl(dense_s, 2)
speed = np.linalg.norm(v, axis=1)

k = (v[:, 0] * a[:, 1] - v[:, 1] * a[:, 0]) / speed**3

points = sat_points.copy()
points[1:-1] = current.x.reshape(-1, 2)

errors = np.linalg.norm(points - sat_points, axis=1)

print("\nKonacni rezultat ciglice 124:")
print(f"Rmin: {1/np.max(np.abs(k)):.5f} m")
print(f"Kmin: {np.min(k):+.8f} 1/m")
print(f"Kmax: {np.max(k):+.8f} 1/m")
print(f"Prekoracenja: {np.sum((k > k_limit + 1e-6) | (k < -1e-6))}")
print(f"Najvece odstupanje: {np.max(errors):.3f} m")

# Ciglica 125 - vizuelna provera P283

import matplotlib.pyplot as plt

curve = spl(dense_s)

fig, ax = plt.subplots(figsize=(10, 9))

# Originalne satelitske tacke
ax.plot(
    sat_points[:, 0],
    sat_points[:, 1],
    "ro--",
    label="Satelitske tacke"
)

# Optimizovane kontrolne tacke
ax.plot(
    points[:, 0],
    points[:, 1],
    "bx",
    markersize=9,
    label="Optimizovane tacke"
)

# Konacna rekonstruisana kriva
ax.plot(
    curve[:, 0],
    curve[:, 1],
    "g-",
    linewidth=2.5,
    label="Rekonstruisana osovina"
)

# Odstupanja kontrolnih tacaka
for i, name in enumerate(names):
    ax.annotate(
        name,
        sat_points[i],
        xytext=(6, 6),
        textcoords="offset points"
    )

    ax.plot(
        [sat_points[i, 0], points[i, 0]],
        [sat_points[i, 1], points[i, 1]],
        "k:",
        linewidth=1
    )

ax.set_aspect("equal", adjustable="box")
ax.set_title("Stelvio P283 - rekonstrukcija osovine puta")
ax.set_xlabel("X [m]")
ax.set_ylabel("Y [m]")
ax.grid(True)
ax.legend()
'''
plt.tight_layout()
plt.savefig("stelvio_p283_check.png", dpi=200)
plt.show()
'''
from scipy.spatial import cKDTree

# Ciglica 126 - rastojanja satelitskih tacaka do krive

curve = spl(dense_s)
tree = cKDTree(curve)

distances, indices = tree.query(sat_points)

print("\nRastojanja satelitskih tacaka do krive:")

for i, name in enumerate(names):
    print(
        f"{name}: {distances[i]:.3f} m "
        f"(s = {dense_s[indices[i]]:.3f} m)"
    )

print(
    f"\nNajvece rastojanje: "
    f"{np.max(distances):.3f} m"
)

# Ciglica 127 - potpisana bocna odstupanja

print("\nBocna odstupanja satelitskih tacaka:")

for i, name in enumerate(names):

    nearest_s = dense_s[indices[i]]
    nearest_point = curve[indices[i]]

    tangent = spl(nearest_s, 1)
    tangent /= np.linalg.norm(tangent)

    offset = sat_points[i] - nearest_point

    signed_distance = (
        tangent[0] * offset[1]
        - tangent[1] * offset[0]
    )

    side = "LEVO" if signed_distance > 0 else "DESNO"

    print(
        f"{name}: {signed_distance:+.3f} m "
        f"({side})"
    )

print("\nCiglica 131 - nova S283a")
print("Lokalne koordinate:", S283a)
print(
    "Rastojanje od S283:",
    f"{np.linalg.norm(S283a - S283):.3f} m"
)
print(
    "Rastojanje od S284:",
    f"{np.linalg.norm(S284 - S283a):.3f} m"
)




v1 = S283a - S283
v2 = S284 - S283a

angle = np.degrees(np.arctan2(
    np.cross(v1, v2),
    np.dot(v1, v2)
))

print("\nCiglica 132 - ugao u S283a")
print(f"Promena pravca: {angle:+.3f} stepeni")

A = S283
B = S283a
C = S284

a = np.linalg.norm(B - C)
b = np.linalg.norm(A - C)
c = np.linalg.norm(A - B)

cross = np.cross(B - A, C - A)

R = a * b * c / (2 * abs(cross))

print("\nCiglica 133 - radijus oko S283a")
print(f"Radijus: {R:.3f} m")
print(f"Precnik: {2*R:.3f} m")

# Ciglica 134 - kontrola nove geometrije

ds_new = np.linalg.norm(
    np.diff(sat_points, axis=0), axis=1
)

s_new = np.concatenate((
    [0.0],
    np.cumsum(ds_new)
))

t_start_new = (
    sat_points[1] - sat_points[0]
) / ds_new[0]

t_end_new = (
    sat_points[-1] - sat_points[-2]
) / ds_new[-1]

spline_new = CubicSpline(
    s_new,
    sat_points,
    axis=0,
    bc_type=(
        (1, t_start_new),
        (1, t_end_new)
    )
)

ss_new = np.linspace(
    s_new[0], s_new[-1], 2000
)

v = spline_new(ss_new, 1)
a = spline_new(ss_new, 2)

speed = np.linalg.norm(v, axis=1)

kappa = (
    v[:, 0] * a[:, 1]
    - v[:, 1] * a[:, 0]
) / speed**3

print("\nCiglica 134 - novi splajn")
print(f"Rmin: {1/np.max(np.abs(kappa)):.3f} m")
print(f"Min brzina parametra: {np.min(speed):.6f}")
print(f"Min zakrivljenost: {np.min(kappa):+.6f}")
print(f"Max zakrivljenost: {np.max(kappa):+.6f}")

# Ciglica 135 - lokacija najmanjeg radijusa

i = np.argmax(np.abs(kappa))

critical_s = ss_new[i]
critical_point = spline_new(critical_s)

distances = np.linalg.norm(
    sat_points - critical_point,
    axis=1
)

j = np.argmin(distances)

print("\nCiglica 135 - kriticna tacka")
print(f"s = {critical_s:.3f} m")
print(f"Koordinate: {critical_point}")
print(f"Zakrivljenost: {kappa[i]:+.6f} 1/m")
print(f"Radijus: {1/abs(kappa[i]):.3f} m")
print(f"Najbliza satelitska tacka: {names[j]}")
print(f"Udaljenost: {distances[j]:.3f} m")

# Ciglica 136 - radijusi susednih trojki

def radius_three_points(A, B, C):
    ab = np.linalg.norm(B - A)
    bc = np.linalg.norm(C - B)
    ac = np.linalg.norm(C - A)

    cross = np.cross(B - A, C - A)

    if abs(cross) < 1e-10:
        return float("inf")

    return ab * bc * ac / (2 * abs(cross))


print("\nCiglica 136 - radijusi oko S283")

for i in [1, 2, 3]:
    R = radius_three_points(
        sat_points[i-1],
        sat_points[i],
        sat_points[i+1]
    )

    print(f"{names[i]}: R = {R:.3f} m")

# Ciglica 137 - probni aproksimacioni B-splajn

from scipy.interpolate import splprep, splev

tck137, u137 = splprep(
    sat_points.T,
    s=4.0,
    k=3
)

u_test137 = np.linspace(0, 1, 2000)

v137 = np.array(
    splev(u_test137, tck137, der=1)
).T

a137 = np.array(
    splev(u_test137, tck137, der=2)
).T

speed137 = np.linalg.norm(v137, axis=1)

kappa137 = (
    v137[:, 0] * a137[:, 1]
    - v137[:, 1] * a137[:, 0]
) / speed137**3

fitted137 = np.array(
    splev(u137, tck137)
).T

errors137 = np.linalg.norm(
    fitted137 - sat_points,
    axis=1
)

print("\nCiglica 137 - aproksimacioni B-splajn")
print(f"Rmin: {1/np.max(np.abs(kappa137)):.3f} m")
print(f"Najvece odstupanje: {np.max(errors137):.3f} m")
print(f"Odstupanje S283: {errors137[2]:.3f} m")
print(f"Min zakrivljenost: {np.min(kappa137):+.6f} 1/m")
print(f"Min brzina parametra: {np.min(speed137):.6f}")

# Ciglica 138 - negativna zakrivljenost B-splajna

i = np.argmin(kappa137)

point = np.array(
    splev(u_test137[i], tck137)
)

distances = np.linalg.norm(
    sat_points - point,
    axis=1
)

j = np.argmin(distances)

print("\nCiglica 138 - desno skretanje")
print(f"Parametar u: {u_test137[i]:.6f}")
print(f"Zakrivljenost: {kappa137[i]:+.6f} 1/m")
print(f"Radijus: {1/abs(kappa137[i]):.3f} m")
print(f"Najbliza tacka: {names[j]}")
print(f"Udaljenost: {distances[j]:.3f} m")

# Ciglica 139 - zavrsna tangenta

segment = S285 - S284a

angle_sat = np.degrees(
    np.arctan2(segment[1], segment[0])
)

tangent = np.array(
    splev(1.0, tck137, der=1)
)

angle_spline = np.degrees(
    np.arctan2(tangent[1], tangent[0])
)

delta = (
    (angle_spline - angle_sat + 180) % 360
) - 180

print("\nCiglica 139 - zavrsna tangenta")
print(f"Satelitski pravac: {angle_sat:.3f} stepeni")
print(f"Tangenta B-splajna: {angle_spline:.3f} stepeni")
print(f"Razlika: {delta:+.3f} stepeni")

# Ciglica 140 - fiksne tangente kroz aproksimirane tacke

adjusted140 = fitted137.copy()

# Krajnje tacke ostaju tacno na satelitskim pozicijama
adjusted140[0] = sat_points[0]
adjusted140[-1] = sat_points[-1]

spline140 = CubicSpline(
    s_new,
    adjusted140,
    axis=0,
    bc_type=(
        (1, t_start_new),
        (1, t_end_new)
    )
)

v140 = spline140(ss_new, 1)
a140 = spline140(ss_new, 2)

speed140 = np.linalg.norm(v140, axis=1)

kappa140 = (
    v140[:, 0] * a140[:, 1]
    - v140[:, 1] * a140[:, 0]
) / speed140**3

errors140 = np.linalg.norm(
    adjusted140 - sat_points,
    axis=1
)

print("\nCiglica 140 - fiksne tangente")
print(f"Rmin: {1/np.max(np.abs(kappa140)):.3f} m")
print(f"Najvece odstupanje: {np.max(errors140):.3f} m")
print(f"Odstupanje S283: {errors140[2]:.3f} m")
print(f"Min zakrivljenost: {np.min(kappa140):+.6f} 1/m")
print(f"Min brzina parametra: {np.min(speed140):.6f}")

# Ciglica 141 - lokacija negativne zakrivljenosti

i = np.argmin(kappa140)

point = spline140(ss_new[i])

distances = np.linalg.norm(
    sat_points - point,
    axis=1
)

j = np.argmin(distances)

print("\nCiglica 141 - negativna zakrivljenost")
print(f"s = {ss_new[i]:.3f} m")
print(f"Zakrivljenost: {kappa140[i]:+.6f} 1/m")
print(f"Radijus: {1/abs(kappa140[i]):.3f} m")
print(f"Najbliza tacka: {names[j]}")
print(f"Udaljenost: {distances[j]:.3f} m")

# Ciglica 142 - negativna zakrivljenost

negative = np.where(kappa140 < -0.002)[0]

print("\nCiglica 142 - desni zaokret")

if len(negative) == 0:
    print("Nema znacajne negativne zakrivljenosti.")
else:
    intervals = np.split(
        negative,
        np.where(np.diff(negative) > 1)[0] + 1
    )

    angles = np.unwrap(
        np.arctan2(v140[:, 1], v140[:, 0])
    )

    for n, interval in enumerate(intervals, 1):
        start = interval[0]
        end = interval[-1]

        delta = np.degrees(
            angles[end] - angles[start]
        )

        print(f"\nInterval {n}:")
        print(f"Pocetak: {ss_new[start]:.3f} m")
        print(f"Kraj: {ss_new[end]:.3f} m")
        print(f"Duzina parametra: {ss_new[end]-ss_new[start]:.3f} m")
        print(f"Promena pravca: {delta:+.3f} stepeni")

# Ciglica 143 - uticaj S282 na ulaz

print("\nCiglica 143 - korekcija S282")

for alpha in [0.0, 0.25, 0.50, 0.75, 1.0]:

    trial = adjusted140.copy()

    trial[1] = (
        (1 - alpha) * adjusted140[1]
        + alpha * sat_points[1]
    )

    spl = CubicSpline(
        s_new,
        trial,
        axis=0,
        bc_type=(
            (1, t_start_new),
            (1, t_end_new)
        )
    )

    v = spl(ss_new, 1)
    a = spl(ss_new, 2)

    speed = np.linalg.norm(v, axis=1)

    k = (
        v[:, 0] * a[:, 1]
        - v[:, 1] * a[:, 0]
    ) / speed**3

    angles = np.unwrap(
        np.arctan2(v[:, 1], v[:, 0])
    )

    dangles = np.diff(angles)

    entry = ss_new[:-1] < 15.0

    right_turn = np.degrees(
        np.minimum(dangles[entry], 0).sum()
    )

    error = np.linalg.norm(
        trial[1] - sat_points[1]
    )

    print(
        f"alpha={alpha:.2f} | "
        f"desni zaokret={right_turn:+.3f}° | "
        f"Rmin={1/np.max(np.abs(k)):.3f} m | "
        f"greska S282={error:.3f} m"
    )

# Ciglica 144 - bocni polozaj S282

origin = sat_points[0]
direction = t_start_new

normal = np.array([
    -direction[1],
     direction[0]
])

print("\nCiglica 144 - bocni polozaj")

for i in [1, 2, 3]:
    original = sat_points[i]
    adjusted_point = adjusted140[i]

    offset_original = np.dot(
        original - origin, normal
    )

    offset_adjusted = np.dot(
        adjusted_point - origin, normal
    )

    print(
        f"{names[i]} | "
        f"satelit={offset_original:+.3f} m | "
        f"aproksimacija={offset_adjusted:+.3f} m"
    )

# Ciglica 145 - pocetna zakrivljenost

print("\nCiglica 145 - pocetna zakrivljenost")

for alpha in [0.0, 0.25, 0.50, 0.75, 1.0]:

    trial = adjusted140.copy()

    trial[1] = (
        (1 - alpha) * adjusted140[1]
        + alpha * sat_points[1]
    )

    spl = CubicSpline(
        s_new,
        trial,
        axis=0,
        bc_type=(
            (1, t_start_new),
            (1, t_end_new)
        )
    )

    v0 = spl(s_new[0], 1)
    a0 = spl(s_new[0], 2)

    k0 = (
        v0[0] * a0[1]
        - v0[1] * a0[0]
    ) / np.linalg.norm(v0)**3

    print(
        f"alpha={alpha:.2f} | "
        f"k0={k0:+.6f} 1/m | "
        f"R0={1/abs(k0):.3f} m"
        if abs(k0) > 1e-10
        else f"alpha={alpha:.2f} | k0=0"
    )

# Ciglica 146 - uticaj duzine pocetne tangente

print("\nCiglica 146 - pocetna tangenta")

for factor in [0.5, 0.75, 1.0, 1.25, 1.5, 2.0]:

    spl = CubicSpline(
        s_new,
        adjusted140,
        axis=0,
        bc_type=(
            (1, factor * t_start_new),
            (1, t_end_new)
        )
    )

    v0 = spl(s_new[0], 1)
    a0 = spl(s_new[0], 2)

    k0 = (
        v0[0] * a0[1]
        - v0[1] * a0[0]
    ) / np.linalg.norm(v0)**3

    print(
        f"factor={factor:.2f} | "
        f"k0={k0:+.6f} 1/m"
    )

    # Ciglica 147 - drugi izvod na ulazu

v0 = spline140(s_new[0], 1)
a0 = spline140(s_new[0], 2)

tangent = v0 / np.linalg.norm(v0)

normal = np.array([
    -tangent[1],
     tangent[0]
])

a_tangent = np.dot(a0, tangent)
a_normal = np.dot(a0, normal)

print("\nCiglica 147 - drugi izvod")
print(f"Brzina parametra: {np.linalg.norm(v0):.6f}")
print(f"Tangencijalna komponenta: {a_tangent:+.6f}")
print(f"Normalna komponenta: {a_normal:+.6f}")# Ciglica 148 - prirodni ulaz

spline148 = CubicSpline(
    s_new,
    adjusted140,
    axis=0,
    bc_type=(
        (2, np.zeros(2)),
        (1, t_end_new)
    )
)

v148 = spline148(s_new[0], 1)
a148 = spline148(s_new[0], 2)

angle148 = np.degrees(
    np.arctan2(v148[1], v148[0])
)

angle_original = np.degrees(
    np.arctan2(t_start_new[1], t_start_new[0])
)

delta148 = (
    (angle148 - angle_original + 180) % 360
) - 180

print("\nCiglica 148 - prirodni ulaz")
print(f"Originalni pravac: {angle_original:.3f} stepeni")
print(f"Novi pravac: {angle148:.3f} stepeni")
print(f"Razlika: {delta148:+.3f} stepeni")
print(f"Drugi izvod: {np.linalg.norm(a148):.9f}")


# Ciglica 149 - kvintni splajn

from scipy.interpolate import make_interp_spline

spline149 = make_interp_spline(
    s_new,
    adjusted140,
    k=5,
    axis=0,
    bc_type=(
        [
            (1, t_start_new),
            (2, np.zeros(2))
        ],
        [
            (1, t_end_new),
            (2, np.zeros(2))
        ]
    )
)

v0 = spline149(s_new[0], 1)
a0 = spline149(s_new[0], 2)

angle0 = np.degrees(
    np.arctan2(v0[1], v0[0])
)

print("\nCiglica 149 - kvintni splajn")
print(f"Pocetni pravac: {angle0:.3f} stepeni")
print(f"Pocetni drugi izvod: {np.linalg.norm(a0):.9f}")
print(f"Zavrsni drugi izvod: {np.linalg.norm(spline149(s_new[-1], 2)):.9f}")




# Ciglica 150 - zakrivljenost kvintnog splajna

v150 = spline149(ss_new, 1)
a150 = spline149(ss_new, 2)

speed150 = np.linalg.norm(v150, axis=1)

kappa150 = (
    v150[:, 0] * a150[:, 1]
    - v150[:, 1] * a150[:, 0]
) / speed150**3

i150 = np.argmax(np.abs(kappa150))

print("\nCiglica 150 - kvintni splajn")
print(f"Rmin: {1/abs(kappa150[i150]):.3f} m")
print(f"Zakrivljenost: {kappa150[i150]:+.6f} 1/m")
print(f"Polozaj: {ss_new[i150]:.3f} m")
print(f"Min brzina parametra: {np.min(speed150):.6f}")

# Ciglica 151 - polozaj kriticne zakrivljenosti

point151 = spline149(ss_new[i150])

dist151 = np.linalg.norm(
    sat_points - point151,
    axis=1
)

j151 = np.argmin(dist151)

print("\nCiglica 151 - kriticna tacka")
print(f"X: {point151[0]:.3f} m")
print(f"Y: {point151[1]:.3f} m")
print(f"Najbliza satelitska tacka: {names[j151]}")
print(f"Udaljenost: {dist151[j151]:.3f} m")
print(f"Zakrivljenost: {kappa150[i150]:+.6f} 1/m")

# Ciglica 152 - odstupanja kvintnog splajna

curve152 = spline149(ss_new)

print("\nCiglica 152 - odstupanja od satelita")

for name, point in zip(names, sat_points):

    distances = np.linalg.norm(
        curve152 - point,
        axis=1
    )

    i = np.argmin(distances)

    print(
        f"{name} | "
        f"odstupanje={distances[i]:.3f} m | "
        f"s={ss_new[i]:.3f} m"
    )

# Ciglica 153 - uticaj pomeranja S283a

direction153 = sat_points[4] - sat_points[2]
direction153 /= np.linalg.norm(direction153)

normal153 = np.array([
    -direction153[1],
     direction153[0]
])

print("\nCiglica 153 - pomeranje S283a")

for offset in [-1.0, -0.5, 0.0, 0.5, 1.0]:

    trial = adjusted140.copy()
    trial[3] += offset * normal153

    spl = make_interp_spline(
        s_new,
        trial,
        k=5,
        axis=0,
        bc_type=(
            [(1, t_start_new), (2, np.zeros(2))],
            [(1, t_end_new), (2, np.zeros(2))]
        )
    )

    v = spl(ss_new, 1)
    a = spl(ss_new, 2)

    speed = np.linalg.norm(v, axis=1)

    k = (
        v[:, 0] * a[:, 1]
        - v[:, 1] * a[:, 0]
    ) / speed**3

    rmin = 1 / np.max(np.abs(k))

    error = np.linalg.norm(
        trial[3] - sat_points[3]
    )

    print(
        f"offset={offset:+.1f} m | "
        f"Rmin={rmin:.3f} m | "
        f"greska kontrolne S283a={error:.3f} m"
    )

# Ciglica 154 - fino ispitivanje S283a

print("\nCiglica 154 - fino pomeranje S283a")

for offset in np.arange(-0.30, 0.301, 0.05):

    trial = adjusted140.copy()
    trial[3] += offset * normal153

    spl = make_interp_spline(
        s_new,
        trial,
        k=5,
        axis=0,
        bc_type=(
            [(1, t_start_new), (2, np.zeros(2))],
            [(1, t_end_new), (2, np.zeros(2))]
        )
    )

    v = spl(ss_new, 1)
    a = spl(ss_new, 2)

    speed = np.linalg.norm(v, axis=1)

    kappa = (
        v[:, 0] * a[:, 1]
        - v[:, 1] * a[:, 0]
    ) / speed**3

    rmin = 1.0 / np.max(np.abs(kappa))

    print(
        f"offset={offset:+.2f} m | "
        f"Rmin={rmin:.3f} m"
    )

# Ciglica 155 - uticaj pomeranja S283

direction155 = sat_points[3] - sat_points[1]
direction155 /= np.linalg.norm(direction155)

normal155 = np.array([
    -direction155[1],
     direction155[0]
])

print("\nCiglica 155 - pomeranje S283")

for offset in [-1.0, -0.5, 0.0, 0.5, 1.0]:

    trial = adjusted140.copy()
    trial[2] += offset * normal155

    spl = make_interp_spline(
        s_new,
        trial,
        k=5,
        axis=0,
        bc_type=(
            [(1, t_start_new), (2, np.zeros(2))],
            [(1, t_end_new), (2, np.zeros(2))]
        )
    )

    v = spl(ss_new, 1)
    a = spl(ss_new, 2)

    speed = np.linalg.norm(v, axis=1)

    kappa = (
        v[:, 0] * a[:, 1]
        - v[:, 1] * a[:, 0]
    ) / speed**3

    rmin = 1.0 / np.max(np.abs(kappa))

    error = np.linalg.norm(
        trial[2] - sat_points[2]
    )

    print(
        f"offset={offset:+.1f} m | "
        f"Rmin={rmin:.3f} m | "
        f"greska kontrolne S283={error:.3f} m"
    )

# Ciglica 156 - zajednicko pomeranje S283 i S283a

results156 = []

for d283 in [-1.0, -0.5, 0.0, 0.5, 1.0]:
    for d283a in [-1.0, -0.5, 0.0, 0.5, 1.0]:

        trial = adjusted140.copy()

        trial[2] += d283 * normal155
        trial[3] += d283a * normal153

        spl = make_interp_spline(
            s_new,
            trial,
            k=5,
            axis=0,
            bc_type=(
                [(1, t_start_new), (2, np.zeros(2))],
                [(1, t_end_new), (2, np.zeros(2))]
            )
        )

        v = spl(ss_new, 1)
        a = spl(ss_new, 2)

        speed = np.linalg.norm(v, axis=1)

        kappa = (
            v[:, 0] * a[:, 1]
            - v[:, 1] * a[:, 0]
        ) / speed**3

        rmin = 1.0 / np.max(np.abs(kappa))

        error283 = np.linalg.norm(
            trial[2] - sat_points[2]
        )

        error283a = np.linalg.norm(
            trial[3] - sat_points[3]
        )

        results156.append((
            rmin, d283, d283a,
            error283, error283a
        ))

results156.sort(reverse=True)

print("\nCiglica 156 - pet najboljih kombinacija")

for rmin, d283, d283a, e283, e283a in results156[:5]:
    print(
        f"S283={d283:+.1f} m | "
        f"S283a={d283a:+.1f} m | "
        f"Rmin={rmin:.3f} m | "
        f"greske={e283:.3f}/{e283a:.3f} m"
    )

# Ciglica 157 - fino zajednicko pomeranje

results157 = []

offsets157 = np.round(
    np.arange(-0.8, -0.19, 0.1), 2
)

for d283 in offsets157:
    for d283a in offsets157:

        trial = adjusted140.copy()

        trial[2] += d283 * normal155
        trial[3] += d283a * normal153

        spl = make_interp_spline(
            s_new,
            trial,
            k=5,
            axis=0,
            bc_type=(
                [(1, t_start_new), (2, np.zeros(2))],
                [(1, t_end_new), (2, np.zeros(2))]
            )
        )

        v = spl(ss_new, 1)
        a = spl(ss_new, 2)

        speed = np.linalg.norm(v, axis=1)

        kappa = (
            v[:, 0] * a[:, 1]
            - v[:, 1] * a[:, 0]
        ) / speed**3

        rmin = 1.0 / np.max(np.abs(kappa))

        results157.append(
            (rmin, d283, d283a)
        )

results157.sort(reverse=True)

print("\nCiglica 157 - pet najboljih")

for rmin, d283, d283a in results157[:5]:
    print(
        f"S283={d283:+.2f} m | "
        f"S283a={d283a:+.2f} m | "
        f"Rmin={rmin:.3f} m"
    )

# Ciglica 158 - prosirena zajednicka pretraga

results158 = []

for d283 in np.round(np.arange(-1.5, -0.69, 0.1), 2):
    for d283a in np.round(np.arange(-1.4, -0.59, 0.1), 2):

        trial = adjusted140.copy()
        trial[2] += d283 * normal155
        trial[3] += d283a * normal153

        spl = make_interp_spline(
            s_new,
            trial,
            k=5,
            axis=0,
            bc_type=(
                [(1, t_start_new), (2, np.zeros(2))],
                [(1, t_end_new), (2, np.zeros(2))]
            )
        )

        v = spl(ss_new, 1)
        a = spl(ss_new, 2)

        speed = np.linalg.norm(v, axis=1)

        kappa = (
            v[:, 0] * a[:, 1]
            - v[:, 1] * a[:, 0]
        ) / speed**3

        rmin = 1.0 / np.max(np.abs(kappa))

        results158.append((rmin, d283, d283a))

results158.sort(reverse=True)

print("\nCiglica 158 - pet najboljih")

for rmin, d283, d283a in results158[:5]:
    print(
        f"S283={d283:+.2f} m | "
        f"S283a={d283a:+.2f} m | "
        f"Rmin={rmin:.3f} m"
    )

# Ciglica 159 - desni zaokreti najboljeg kandidata

trial159 = adjusted140.copy()

trial159[2] += -0.80 * normal155
trial159[3] += -0.70 * normal153

spline159 = make_interp_spline(
    s_new,
    trial159,
    k=5,
    axis=0,
    bc_type=(
        [(1, t_start_new), (2, np.zeros(2))],
        [(1, t_end_new), (2, np.zeros(2))]
    )
)

v159 = spline159(ss_new, 1)
a159 = spline159(ss_new, 2)

speed159 = np.linalg.norm(v159, axis=1)

kappa159 = (
    v159[:, 0] * a159[:, 1]
    - v159[:, 1] * a159[:, 0]
) / speed159**3

angles159 = np.unwrap(
    np.arctan2(v159[:, 1], v159[:, 0])
)

right159 = np.degrees(
    np.minimum(np.diff(angles159), 0).sum()
)

total159 = np.degrees(
    angles159[-1] - angles159[0]
)

print("\nCiglica 159 - geometrija kandidata")
print(f"Rmin: {1/np.max(np.abs(kappa159)):.3f} m")
print(f"Min zakrivljenost: {np.min(kappa159):+.6f} 1/m")
print(f"Ukupni desni zaokreti: {right159:+.3f} stepeni")
print(f"Ukupna promena pravca: {total159:+.3f} stepeni")
print(f"Min brzina parametra: {np.min(speed159):.6f}")

# Ciglica 160 - intervali desnog skretanja

negative160 = np.where(kappa159 < -0.002)[0]

print("\nCiglica 160 - desni zaokreti")

if len(negative160) == 0:
    print("Nema znacajne negativne zakrivljenosti.")
else:
    intervals160 = np.split(
        negative160,
        np.where(np.diff(negative160) > 1)[0] + 1
    )

    for n, interval in enumerate(intervals160, 1):
        i0 = interval[0]
        i1 = interval[-1]

        # Ukljucujemo susedne uzorke da ne izgubimo
        # deo promene pravca na granicama intervala.
        start = max(i0 - 1, 0)
        end = min(i1 + 1, len(ss_new) - 1)

        delta = np.degrees(
            angles159[end] - angles159[start]
        )

        print(f"\nInterval {n}:")
        print(f"Pocetak: {ss_new[i0]:.3f} m")
        print(f"Kraj: {ss_new[i1]:.3f} m")
        print(f"Promena pravca: {delta:+.3f} stepeni")
        print(f"Min zakrivljenost: {np.min(kappa159[interval]):+.6f} 1/m")

# Ciglica 161 - pravci susednih segmenata

print("\nCiglica 161 - pravci puta")

for i, j in [(0, 1), (1, 2), (4, 5), (5, 6)]:

    d = sat_points[j] - sat_points[i]

    angle = np.degrees(
        np.arctan2(d[1], d[0])
    )

    print(
        f"{names[i]}-{names[j]}: "
        f"{angle:.3f} stepeni"
    )

print("\nGranice splajna:")

print(
    "Ulaz:",
    f"{np.degrees(np.arctan2(t_start_new[1], t_start_new[0])):.3f}"
)

print(
    "Izlaz:",
    f"{np.degrees(np.arctan2(t_end_new[1], t_end_new[0])):.3f}"
)

# Ciglica 162 - promene pravca satelitske polilinije

segments162 = np.diff(sat_points, axis=0)

angles162 = np.unwrap(
    np.arctan2(
        segments162[:, 1],
        segments162[:, 0]
    )
)

print("\nCiglica 162 - satelitski zaokreti")

for i in range(len(angles162) - 1):

    delta = np.degrees(
        angles162[i + 1] - angles162[i]
    )

    print(
        f"{names[i+1]} | "
        f"promena={delta:+.3f} stepeni"
    )

print(
    "Ukupna promena:",
    f"{np.degrees(angles162[-1]-angles162[0]):+.3f} stepeni"
)

# Ciglica 163 - lokalni PCHIP

from scipy.interpolate import PchipInterpolator

px163 = PchipInterpolator(s_new, adjusted140[:, 0])
py163 = PchipInterpolator(s_new, adjusted140[:, 1])

vx163 = px163(ss_new, 1)
vy163 = py163(ss_new, 1)

ax163 = px163(ss_new, 2)
ay163 = py163(ss_new, 2)

speed163 = np.hypot(vx163, vy163)

kappa163 = (
    vx163 * ay163 - vy163 * ax163
) / speed163**3

angles163 = np.unwrap(
    np.arctan2(vy163, vx163)
)

right163 = np.degrees(
    np.minimum(np.diff(angles163), 0).sum()
)

print("\nCiglica 163 - lokalni PCHIP")
print(f"Rmin: {1/np.max(np.abs(kappa163)):.3f} m")
print(f"Desni zaokreti: {right163:+.3f} stepeni")
print(f"Min brzina parametra: {np.min(speed163):.6f}")
print(f"Ukupna promena pravca: {np.degrees(angles163[-1]-angles163[0]):+.3f} stepeni")

# Ciglica 164 - kriticna tacka PCHIP krive

i164 = np.argmax(np.abs(kappa163))

point164 = np.array([
    px163(ss_new[i164]),
    py163(ss_new[i164])
])

dist164 = np.linalg.norm(
    sat_points - point164,
    axis=1
)

j164 = np.argmin(dist164)

print("\nCiglica 164 - kriticna tacka PCHIP")
print(f"s = {ss_new[i164]:.3f} m")
print(f"Rmin = {1/abs(kappa163[i164]):.3f} m")
print(f"Zakrivljenost = {kappa163[i164]:+.6f} 1/m")
print(f"Najbliza tacka: {names[j164]}")
print(f"Udaljenost: {dist164[j164]:.3f} m")

# Ciglica 165 - zakrivljenost oko S283a

s0 = s_new[3]

print("\nCiglica 165 - PCHIP oko S283a")

for ds in [-0.10, -0.01, 0.01, 0.10]:

    s = s0 + ds

    vx = px163(s, 1)
    vy = py163(s, 1)

    ax = px163(s, 2)
    ay = py163(s, 2)

    speed = np.hypot(vx, vy)

    kappa = (
        vx * ay - vy * ax
    ) / speed**3

    print(
        f"ds={ds:+.2f} m | "
        f"kappa={kappa:+.6f} 1/m | "
        f"R={1/abs(kappa):.3f} m"
    )

    # Ciglica 166 - duzine satelitskih segmenata

print("\nCiglica 166 - duzine segmenata")

total166 = 0.0

for i in range(len(sat_points) - 1):

    length = np.linalg.norm(
        sat_points[i + 1] - sat_points[i]
    )

    total166 += length

    print(
        f"{names[i]}-{names[i+1]}: "
        f"{length:.3f} m"
    )

print(f"Ukupna duzina polilinije: {total166:.3f} m")

# Ciglica 167 - duzina kruznog luka R4.5

R167 = 4.5

print("\nCiglica 167 - kruzni luk R4.5")

for angle in [120, 140, 160, 176.022, 180]:

    length = R167 * np.radians(angle)

    print(
        f"Ugao={angle:.3f} stepeni | "
        f"Duzina luka={length:.3f} m"
    )

# Ciglica 168 - tetiva centralnog zaokreta

A168 = sat_points[1]  # S282
B168 = sat_points[4]  # S284

chord168 = np.linalg.norm(B168 - A168)

R168 = 4.5
angle168 = 176.022

theoretical168 = (
    2 * R168 * np.sin(np.radians(angle168 / 2))
)

print("\nCiglica 168 - centralna tetiva")
print(f"S282-S284: {chord168:.3f} m")
print(f"Tetiva R4.5: {theoretical168:.3f} m")
print(f"Razlika: {chord168-theoretical168:+.3f} m")

# Ciglica 169 - centri kruznice R4.5

A169 = sat_points[1]  # S282
B169 = sat_points[4]  # S284

R169 = 4.5

d169 = B169 - A169
c169 = np.linalg.norm(d169)

print("\nCiglica 169 - centri R4.5")
print(f"Tetiva: {c169:.6f} m")
print(f"Precnik: {2 * R169:.6f} m")

if c169 > 2 * R169:
    print("Nema kruznice R4.5 kroz obe tacke.")
else:
    midpoint169 = (A169 + B169) / 2

    normal169 = np.array([
        -d169[1],
         d169[0]
    ]) / c169

    h169 = np.sqrt(
        max(0.0, R169**2 - (c169 / 2)**2)
    )

    C1_169 = midpoint169 + h169 * normal169
    C2_169 = midpoint169 - h169 * normal169

    print(f"Centar 1: {C1_169}")
    print(f"Centar 2: {C2_169}")
    print(f"Udaljenost centara od sredine: {h169:.6f} m")

# Ciglica 170 - centralna kruznica kroz S282 i S284

A170 = sat_points[1]
B170 = sat_points[4]

C170 = (A170 + B170) / 2
R170 = np.linalg.norm(B170 - A170) / 2

print("\nCiglica 170 - centralna kruznica")
print(f"Centar: {C170}")
print(f"Radijus: {R170:.6f} m")

for i in [2, 3]:
    distance = np.linalg.norm(sat_points[i] - C170)
    deviation = distance - R170

    print(
        f"{names[i]} | "
        f"rastojanje={distance:.3f} m | "
        f"odstupanje={deviation:+.3f} m"
    )

# Ciglica 171 - ugaoni polozaji oko centra

print("\nCiglica 171 - uglovi oko centra")

angles171 = []

for i in [1, 2, 3, 4]:

    v = sat_points[i] - C170

    angle = np.degrees(
        np.arctan2(v[1], v[0])
    )

    angles171.append(angle)

    print(
        f"{names[i]}: "
        f"{angle:.3f} stepeni"
    )

unwrapped171 = np.degrees(
    np.unwrap(np.radians(angles171))
)

print("\nPromene uglova:")

for j in range(3):

    delta = unwrapped171[j+1] - unwrapped171[j]

    print(
        f"{names[j+1]} -> {names[j+2]}: "
        f"{delta:+.3f} stepeni"
    )

print(
    f"Ukupno: "
    f"{unwrapped171[-1]-unwrapped171[0]:+.3f} stepeni"
)

# Ciglica 172 - tangenta kruznice kod S283a

v172 = sat_points[3] - C170

tangent172 = np.degrees(
    np.arctan2(v172[1], v172[0])
) + 90.0

chord172 = sat_points[4] - sat_points[2]

direction172 = np.degrees(
    np.arctan2(chord172[1], chord172[0])
)

difference172 = (
    (tangent172 - direction172 + 180) % 360
) - 180

print("\nCiglica 172 - tangenta S283a")
print(f"Tangenta kruznice: {tangent172:.3f} stepeni")
print(f"Pravac S283-S284: {direction172:.3f} stepeni")
print(f"Razlika: {difference172:+.3f} stepeni")

# Ciglica 173 - ulazna i izlazna tangenta kruznice

print("\nCiglica 173 - tangente centralne kruznice")

def angle173(v):
    return np.degrees(np.arctan2(v[1], v[0]))

def diff173(a, b):
    return (a - b + 180) % 360 - 180

entry173 = angle173(
    sat_points[1] - sat_points[0]
)

exit173 = angle173(
    sat_points[5] - sat_points[4]
)

circle_entry173 = (
    angle173(sat_points[1] - C170) + 90
) % 360

circle_exit173 = (
    angle173(sat_points[4] - C170) + 90
) % 360

print(f"Ulazni pravac S281-S282: {entry173:.3f}")
print(f"Tangenta kruznice S282: {circle_entry173:.3f}")
print(f"Razlika ulaza: {diff173(circle_entry173, entry173):+.3f}")

print(f"Izlazni pravac S284-S284a: {exit173:.3f}")
print(f"Tangenta kruznice S284: {circle_exit173:.3f}")
print(f"Razlika izlaza: {diff173(circle_exit173, exit173):+.3f}")

# Ciglica 174 - radijalna odstupanja od kruznice

print("\nCiglica 174 - odstupanja od R4.500982")

for i in range(7):

    distance = np.linalg.norm(
        sat_points[i] - C170
    )

    deviation = distance - R170

    print(
        f"{names[i]:6s} | "
        f"R={distance:8.3f} m | "
        f"odstupanje={deviation:+8.3f} m"
    )

# Ciglica 175 - S283 u odnosu na ulazni pravac

A175 = sat_points[0]  # S281
B175 = sat_points[1]  # S282
P175 = sat_points[2]  # S283

direction175 = B175 - A175
direction175 /= np.linalg.norm(direction175)

v175 = P175 - B175

along175 = np.dot(v175, direction175)

cross175 = (
    direction175[0] * v175[1]
    - direction175[1] * v175[0]
)

print("\nCiglica 175 - polozaj S283")
print(f"Uzduzno od S282: {along175:+.3f} m")
print(f"Poprecno od pravca: {cross175:+.3f} m")
print(f"Rastojanje S282-S283: {np.linalg.norm(v175):.3f} m")

# Ciglica 176 - kruzni luk od S282

R176 = 4.5

A176 = sat_points[1]  # S282
P176 = sat_points[2]  # S283

t176 = sat_points[1] - sat_points[0]
t176 = t176 / np.linalg.norm(t176)

n176 = np.array([-t176[1], t176[0]])

# Centar levog kruznog luka
C176 = A176 + R176 * n176

distance176 = np.linalg.norm(P176 - C176)

print("\nCiglica 176 - kruznica tangentna u S282")
print(f"Centar: {C176}")
print(f"Radijus: {R176:.3f} m")
print(f"Rastojanje S283-centar: {distance176:.3f} m")
print(f"Odstupanje S283: {distance176-R176:+.3f} m")

# Ciglica 177 - radijus kroz S282 i S283

x177 = along175
y177 = cross175

R177 = (
    x177**2 + y177**2
) / (2 * y177)

C177 = sat_points[1] + R177 * n176

print("\nCiglica 177 - ulazna kruznica")

print(f"Uzduzno x: {x177:.6f} m")
print(f"Poprecno y: {y177:.6f} m")

print(f"Radijus: {R177:.6f} m")
print(f"Centar: {C177}")

print(
    "Provera S283:",
    f"{np.linalg.norm(sat_points[2]-C177)-R177:+.6f} m"
)

# Ciglica 178 - tangenta ulazne kruznice u S283

v178 = sat_points[2] - C177

tangent178 = (
    np.degrees(np.arctan2(v178[1], v178[0]))
    + 90.0
) % 360

next178 = sat_points[3] - sat_points[2]

direction178 = (
    np.degrees(np.arctan2(next178[1], next178[0]))
) % 360

difference178 = (
    (direction178 - tangent178 + 180) % 360
) - 180

print("\nCiglica 178 - tangenta u S283")
print(f"Tangenta R9.528: {tangent178:.3f} stepeni")
print(f"Pravac S283-S283a: {direction178:.3f} stepeni")
print(f"Razlika: {difference178:+.3f} stepeni")

# Ciglica 179 - promena tangente S283 do S283a

entry179 = tangent178
exit179 = tangent172 % 360

delta179 = (
    (exit179 - entry179 + 180) % 360
) - 180

length179 = np.linalg.norm(
    sat_points[3] - sat_points[2]
)

print("\nCiglica 179 - promena tangente")

print(f"Tangenta u S283: {entry179:.3f} stepeni")
print(f"Tangenta u S283a: {exit179:.3f} stepeni")
print(f"Promena pravca: {delta179:+.3f} stepeni")
print(f"Tetiva S283-S283a: {length179:.3f} m")

# Ciglica 180 - geometrija spojne krive

theta0 = tangent178
theta1 = tangent172 % 360

chord180 = sat_points[3] - sat_points[2]

theta_chord = (
    np.degrees(
        np.arctan2(chord180[1], chord180[0])
    ) % 360
)

def angle_diff180(a, b):
    return (a - b + 180) % 360 - 180

delta_start = angle_diff180(
    theta_chord, theta0
)

delta_end = angle_diff180(
    theta1, theta_chord
)

print("\nCiglica 180 - geometrija spoja")
print(f"Pocetna tangenta: {theta0:.3f} stepeni")
print(f"Pravac tetive: {theta_chord:.3f} stepeni")
print(f"Zavrsna tangenta: {theta1:.3f} stepeni")
print(f"Od pocetne do tetive: {delta_start:+.3f} stepeni")
print(f"Od tetive do zavrsne: {delta_end:+.3f} stepeni")

# Ciglica 181 - tetiva u koordinatama pocetne tangente

theta181 = np.radians(tangent178)

t181 = np.array([
    np.cos(theta181),
    np.sin(theta181)
])

n181 = np.array([
    -t181[1],
     t181[0]
])

d181 = sat_points[3] - sat_points[2]

x181 = np.dot(d181, t181)
y181 = np.dot(d181, n181)

print("\nCiglica 181 - lokalna tetiva")
print(f"Uzduzno x: {x181:+.6f} m")
print(f"Poprecno y: {y181:+.6f} m")
print(f"Duzina tetive: {np.linalg.norm(d181):.6f} m")
print(f"Ugao skretanja: {delta179:.3f} stepeni")

# Ciglica 182 - referentni kruzni luk R4.5

R182 = 4.5
theta182 = np.radians(delta179)

x182 = R182 * np.sin(theta182)
y182 = R182 * (1 - np.cos(theta182))

L182 = R182 * theta182

print("\nCiglica 182 - referentni luk R4.5")

print(f"Duzina luka: {L182:.6f} m")
print(f"Uzduzno kruznica: {x182:.6f} m")
print(f"Poprecno kruznica: {y182:.6f} m")

print(f"Stvarno x: {x181:.6f} m")
print(f"Stvarno y: {y181:.6f} m")

print(f"Razlika x: {x181-x182:+.6f} m")
print(f"Razlika y: {y181-y182:+.6f} m")

# Ciglica 183 - projekcije tetive na krajnje tangente

theta_end183 = np.radians(tangent172)

t_end183 = np.array([
    np.cos(theta_end183),
    np.sin(theta_end183)
])

d183 = sat_points[3] - sat_points[2]

projection_start183 = np.dot(d183, t181)
projection_end183 = np.dot(d183, t_end183)

print("\nCiglica 183 - projekcije tetive")
print(f"Na pocetnu tangentu: {projection_start183:+.6f} m")
print(f"Na zavrsnu tangentu: {projection_end183:+.6f} m")
print(f"Ugao promene: {delta179:.3f} stepeni")

# Ciglica 184 - neophodan uslov za Rmin >= 4.5

theta184 = np.radians(delta179)

bisector_angle184 = (
    np.radians(tangent178) + theta184 / 2
)

bisector184 = np.array([
    np.cos(bisector_angle184),
    np.sin(bisector_angle184)
])

d184 = sat_points[3] - sat_points[2]

actual184 = np.dot(d184, bisector184)

R184 = 4.5

minimum184 = (
    2 * R184 * np.sin(theta184 / 2)
)

print("\nCiglica 184 - uslov minimalnog radijusa")
print(f"Stvarna projekcija: {actual184:.6f} m")
print(f"Minimalna projekcija: {minimum184:.6f} m")
print(f"Razlika: {actual184-minimum184:+.6f} m")
print(f"Uslov ispunjen: {actual184 >= minimum184}")

# Ciglica 185 - granica radijusa spojne krive

R_limit185 = actual184 / (
    2 * np.sin(theta184 / 2)
)

print("\nCiglica 185 - granica radijusa")
print(f"Najveci dozvoljeni Rmin: {R_limit185:.6f} m")
print(f"Projektni Rmin: 4.500000 m")
print(f"Razlika: {R_limit185-4.5:+.6f} m")

# Ciglica 186 - siri spoj S282 do S283a

A186 = sat_points[1]  # S282
B186 = sat_points[3]  # S283a

theta0_186 = entry173 % 360
theta1_186 = tangent172 % 360

delta186 = (
    theta1_186 - theta0_186
) % 360

theta186 = np.radians(delta186)

bisector186 = np.radians(theta0_186) + theta186 / 2

b186 = np.array([
    np.cos(bisector186),
    np.sin(bisector186)
])

d186 = B186 - A186

actual186 = np.dot(d186, b186)

minimum186 = (
    2 * 4.5 * np.sin(theta186 / 2)
)

Rlimit186 = actual186 / (
    2 * np.sin(theta186 / 2)
)

print("\nCiglica 186 - siri spoj")

print(f"Promena tangente: {delta186:.3f} stepeni")
print(f"Duzina tetive: {np.linalg.norm(d186):.3f} m")
print(f"Stvarna projekcija: {actual186:.3f} m")
print(f"Potrebna projekcija R4.5: {minimum186:.3f} m")
print(f"Granica Rmin: {Rlimit186:.3f} m")
print(f"Uslov ispunjen: {actual186 >= minimum186}")

# Ciglica 187 - spoj S282 do S284

A187 = sat_points[1]  # S282
B187 = sat_points[4]  # S284

theta0_187 = entry173 % 360
theta1_187 = circle_exit173 % 360

delta187 = (theta1_187 - theta0_187) % 360

theta187 = np.radians(delta187)

bisector187 = np.radians(theta0_187) + theta187 / 2

b187 = np.array([
    np.cos(bisector187),
    np.sin(bisector187)
])

d187 = B187 - A187

actual187 = np.dot(d187, b187)

minimum187 = 2 * 4.5 * np.sin(theta187 / 2)

Rlimit187 = actual187 / (
    2 * np.sin(theta187 / 2)
)

print("\nCiglica 187 - spoj S282-S284")
print(f"Promena tangente: {delta187:.3f} stepeni")
print(f"Duzina tetive: {np.linalg.norm(d187):.3f} m")
print(f"Stvarna projekcija: {actual187:.3f} m")
print(f"Potrebna projekcija R4.5: {minimum187:.3f} m")
print(f"Granica Rmin: {Rlimit187:.3f} m")
print(f"Uslov ispunjen: {actual187 >= minimum187}")

# Ciglica 188 - raspored tangenti i tetive

theta_chord188 = (
    np.degrees(
        np.arctan2(d187[1], d187[0])
    ) % 360
)

theta_start188 = theta0_187
theta_end188 = theta_start188 + delta187

chord_unwrapped188 = (
    theta_start188
    + (theta_chord188 - theta_start188) % 360
)

print("\nCiglica 188 - raspored pravaca")

print(f"Pocetna tangenta: {theta_start188:.3f}")
print(f"Pravac tetive: {chord_unwrapped188:.3f}")
print(f"Zavrsna tangenta: {theta_end188:.3f}")

print(
    f"Od pocetne do tetive: "
    f"{chord_unwrapped188-theta_start188:+.3f}"
)

print(
    f"Od tetive do zavrsne: "
    f"{theta_end188-chord_unwrapped188:+.3f}"
)

print(
    "Tetiva izmedju tangenti:",
    theta_start188 <= chord_unwrapped188 <= theta_end188
)

# Ciglica 189 - tetiva u sistemu simetrale

normal189 = np.array([
    -b187[1],
     b187[0]
])

parallel189 = np.dot(d187, b187)
perpendicular189 = np.dot(d187, normal189)

print("\nCiglica 189 - komponente tetive")

print(f"Uz simetralu: {parallel189:+.6f} m")
print(f"Normalno na simetralu: {perpendicular189:+.6f} m")

print(
    f"Ukupna duzina: "
    f"{np.hypot(parallel189, perpendicular189):.6f} m"
)

print(
    f"Provera tetive: "
    f"{np.linalg.norm(d187):.6f} m"
)

# Ciglica 190 - odstupanje od referentnog kruznog luka

R190 = 4.5

theta190 = np.radians(delta187)

x190 = R190 * np.sin(theta190)
y190 = R190 * (1 - np.cos(theta190))

t190 = np.array([
    np.cos(np.radians(theta0_187)),
    np.sin(np.radians(theta0_187))
])

n190 = np.array([
    -t190[1],
     t190[0]
])

end190 = A187 + x190*t190 + y190*n190

error190 = B187 - end190

print("\nCiglica 190 - referentni luk R4.5")

print(f"Kraj kruznog luka: {end190}")
print(f"Stvarna tacka S284: {B187}")
print(f"Razlika X: {error190[0]:+.6f} m")
print(f"Razlika Y: {error190[1]:+.6f} m")
print(f"Ukupno odstupanje: {np.linalg.norm(error190):.6f} m")

# Ciglica 191 - rezerva geometrijskog uslova

R191 = 4.5

minimum191 = (
    2 * R191 * np.sin(theta187 / 2)
)

reserve191 = actual187 - minimum191

Rlimit191 = actual187 / (
    2 * np.sin(theta187 / 2)
)

print("\nCiglica 191 - geometrijska rezerva")

print(f"Stvarna projekcija: {actual187:.9f} m")
print(f"Minimalna projekcija: {minimum191:.9f} m")
print(f"Rezerva: {reserve191:+.9f} m")
print(f"Gornja granica Rmin: {Rlimit191:.9f} m")

# Ciglica 192 - projekcije krajnjih tangenti

t_start192 = np.array([
    np.cos(np.radians(theta0_187)),
    np.sin(np.radians(theta0_187))
])

t_end192 = np.array([
    np.cos(np.radians(theta1_187)),
    np.sin(np.radians(theta1_187))
])

print("\nCiglica 192 - projekcije tangenti")

print(
    "Pocetna na simetralu:",
    f"{np.dot(t_start192, b187):+.9f}"
)

print(
    "Zavrsna na simetralu:",
    f"{np.dot(t_end192, b187):+.9f}"
)

print(
    "Pocetna na normalu:",
    f"{np.dot(t_start192, normal189):+.9f}"
)

print(
    "Zavrsna na normalu:",
    f"{np.dot(t_end192, normal189):+.9f}"
)

# Ciglica 193 - pravac + kruzni luk + pravac

M193 = np.column_stack([
    t_start192,
    t_end192
])

rhs193 = B187 - end190

a193, b193 = np.linalg.solve(M193, rhs193)

print("\nCiglica 193 - geometrijski spoj")

print(f"Pocetni pravac a: {a193:+.6f} m")
print(f"Zavrsni pravac b: {b193:+.6f} m")

print(
    "Oba pravca nenegativna:",
    a193 >= 0 and b193 >= 0
)

print(
    "Provera ostatka:",
    np.linalg.norm(
        M193 @ np.array([a193, b193]) - rhs193
    )
)

# Ciglica 194 - osetljivost na pocetnu tangentu

print("\nCiglica 194 - promena pocetne tangente")

for correction in [-10, -5, 0, 5, 10]:

    start_angle = theta0_187 + correction
    turn_angle = (theta1_187 - start_angle) % 360

    t0 = np.array([
        np.cos(np.radians(start_angle)),
        np.sin(np.radians(start_angle))
    ])

    n0 = np.array([-t0[1], t0[0]])

    theta = np.radians(turn_angle)

    arc_displacement = 4.5 * (
        np.sin(theta) * t0
        + (1 - np.cos(theta)) * n0
    )

    remaining = d187 - arc_displacement

    M = np.column_stack([t0, t_end192])

    a, b = np.linalg.solve(M, remaining)

    print(
        f"Korekcija={correction:+3d}° | "
        f"a={a:+.3f} m | "
        f"b={b:+.3f} m | "
        f"moguce={a >= 0 and b >= 0}"
    )

    # Ciglica 195 - detaljna provera tangente

print("\nCiglica 195 - interval +5 do +10")

for correction in np.arange(5.0, 10.01, 0.5):

    start_angle = theta0_187 + correction
    turn_angle = (theta1_187 - start_angle) % 360

    t0 = np.array([
        np.cos(np.radians(start_angle)),
        np.sin(np.radians(start_angle))
    ])

    n0 = np.array([-t0[1], t0[0]])

    theta = np.radians(turn_angle)

    arc_displacement = 4.5 * (
        np.sin(theta) * t0
        + (1 - np.cos(theta)) * n0
    )

    remaining = d187 - arc_displacement

    M = np.column_stack([t0, t_end192])

    a, b = np.linalg.solve(M, remaining)

    print(
        f"{correction:+5.1f}° | "
        f"a={a:+.4f} | "
        f"b={b:+.4f} | "
        f"OK={a >= 0 and b >= 0}"
    )

    # Ciglica 196 - stabilnost kandidata

print("\nCiglica 196 - stabilnost spoja")

for correction in [8.0, 8.5, 9.0]:

    start_angle = theta0_187 + correction
    turn_angle = (theta1_187 - start_angle) % 360

    t0 = np.array([
        np.cos(np.radians(start_angle)),
        np.sin(np.radians(start_angle))
    ])

    t1 = t_end192

    M = np.column_stack([t0, t1])

    theta = np.radians(turn_angle)

    n0 = np.array([-t0[1], t0[0]])

    arc = 4.5 * (
        np.sin(theta) * t0
        + (1 - np.cos(theta)) * n0
    )

    a, b = np.linalg.solve(M, d187 - arc)

    print(
        f"Korekcija={correction:+.1f}° | "
        f"cond={np.linalg.cond(M):.2f} | "
        f"luk={4.5*theta:.3f} m | "
        f"a={a:.3f} | b={b:.3f}"
    )
    # Ciglica 197 - odstupanje od S283 i S283a

print("\nCiglica 197 - satelitska odstupanja")

for correction in [8.0, 8.5, 9.0]:

    start_angle = theta0_187 + correction
    turn_angle = (theta1_187 - start_angle) % 360

    alpha = np.radians(start_angle)
    theta = np.radians(turn_angle)

    t0 = np.array([np.cos(alpha), np.sin(alpha)])
    n0 = np.array([-t0[1], t0[0]])

    arc = 4.5 * (
        np.sin(theta) * t0
        + (1 - np.cos(theta)) * n0
    )

    M = np.column_stack([t0, t_end192])
    a, b = np.linalg.solve(M, d187 - arc)

    entry = A187 + a * t0

    angles = np.linspace(0, theta, 2001)

    arc_points = entry + 4.5 * (
        np.sin(angles)[:, None] * t0
        + (1 - np.cos(angles))[:, None] * n0
    )

    path = np.vstack([
        np.linspace(A187, entry, 30),
        arc_points,
        np.linspace(arc_points[-1], B187, 30)
    ])

    def distance_to_path(point):
        return np.min(
            np.linalg.norm(path - point, axis=1)
        )

    d283 = distance_to_path(sat_points[2])
    d283a = distance_to_path(sat_points[3])

    print(
        f"+{correction:.1f}° | "
        f"S283={d283:.3f} m | "
        f"S283a={d283a:.3f} m"
    )

    # Ciglica 198 - potpisano odstupanje S283

correction198 = 8.5

alpha198 = np.radians(theta0_187 + correction198)
theta198 = np.radians(
    (theta1_187 - (theta0_187 + correction198)) % 360
)

t198 = np.array([
    np.cos(alpha198),
    np.sin(alpha198)
])

n198 = np.array([-t198[1], t198[0]])

arc198 = 4.5 * (
    np.sin(theta198) * t198
    + (1 - np.cos(theta198)) * n198
)

a198, b198 = np.linalg.solve(
    np.column_stack([t198, t_end192]),
    d187 - arc198
)

entry198 = A187 + a198 * t198

angles198 = np.linspace(0, theta198, 2001)

points198 = entry198 + 4.5 * (
    np.sin(angles198)[:, None] * t198
    + (1 - np.cos(angles198))[:, None] * n198
)

target198 = sat_points[2]

idx198 = np.argmin(
    np.linalg.norm(points198 - target198, axis=1)
)

nearest198 = points198[idx198]

tangent_angle198 = alpha198 + angles198[idx198]

normal198 = np.array([
    -np.sin(tangent_angle198),
    np.cos(tangent_angle198)
])

signed198 = np.dot(
    target198 - nearest198,
    normal198
)

print("\nCiglica 198 - polozaj S283")
print(f"Najbliza tacka luka: {nearest198}")
print(f"Ugao na luku: {np.degrees(angles198[idx198]):.3f}°")
print(f"Potpisano odstupanje: {signed198:+.6f} m")
print(f"Unutrasnja strana: {signed198 > 0}")

# Ciglica 199 - S283 prema referentnom luku R4.5

angles199 = np.linspace(0, theta190, 3001)

points199 = A187 + R190 * (
    np.sin(angles199)[:, None] * t190
    + (1 - np.cos(angles199))[:, None] * n190
)

target199 = sat_points[2]

idx199 = np.argmin(
    np.linalg.norm(points199 - target199, axis=1)
)

nearest199 = points199[idx199]

tangent_angle199 = (
    np.radians(theta0_187) + angles199[idx199]
)

normal199 = np.array([
    -np.sin(tangent_angle199),
    np.cos(tangent_angle199)
])

signed199 = np.dot(
    target199 - nearest199,
    normal199
)

print("\nCiglica 199 - referentni luk R4.5")

print(
    f"Ugao na luku: "
    f"{np.degrees(angles199[idx199]):.3f}°"
)

print(
    f"Udaljenost S283: "
    f"{np.linalg.norm(target199 - nearest199):.6f} m"
)

print(
    f"Potpisano odstupanje: "
    f"{signed199:+.6f} m"
)

print(
    f"Razlika prema Ciglici 198: "
    f"{signed199 - signed198:+.6f} m"
)

# Ciglica 200 - radijalni polozaj S283

center200 = A187 + R190 * n190

distance200 = np.linalg.norm(
    sat_points[2] - center200
)

radial_error200 = distance200 - R190

print("\nCiglica 200 - radijalna provera")

print(f"Centar kruznice: {center200}")
print(f"Udaljenost S283 od centra: {distance200:.6f} m")
print(f"Radijalno odstupanje: {radial_error200:+.6f} m")

print(
    "Razlika prema Ciglici 199:",
    f"{radial_error200 + signed199:+.9f} m"
)
# Ciglica 201 - kruznica kroz S282 i S283

A201 = sat_points[1]   # S282
P201 = sat_points[2]   # S283

d201 = P201 - A201

normal_projection201 = np.dot(d201, n190)

R201 = (
    np.dot(d201, d201)
    / (2 * normal_projection201)
)

C201 = A201 + R201 * n190

print("\nCiglica 201 - kruznica S282-S283")

print(f"Projekcija na levu normalu: {normal_projection201:+.6f} m")
print(f"Radijus: {R201:.6f} m")
print(f"Centar: {C201}")
print(
    f"Provera S283: "
    f"{np.linalg.norm(P201 - C201) - abs(R201):+.9f} m"
)

# Ciglica 202 - tangenta kruznice u S283

radius_vector202 = P201 - C201

tangent202 = np.array([
    -radius_vector202[1],
    radius_vector202[0]
]) / R201

angle202 = np.degrees(
    np.arctan2(tangent202[1], tangent202[0])
) % 360

segment202 = sat_points[3] - sat_points[2]

segment_angle202 = np.degrees(
    np.arctan2(segment202[1], segment202[0])
) % 360

difference202 = (
    segment_angle202 - angle202 + 180
) % 360 - 180

print("\nCiglica 202 - tangenta u S283")

print(f"Tangenta kruznice: {angle202:.6f}°")
print(f"Pravac S283-S283a: {segment_angle202:.6f}°")
print(f"Razlika pravaca: {difference202:+.6f}°")
print(f"Radijus kruznice: {R201:.6f} m")

# Ciglica 203 - kruznica S283-S283a

A203 = sat_points[2]
B203 = sat_points[3]

alpha203 = np.radians(angle202)

t203 = np.array([
    np.cos(alpha203),
    np.sin(alpha203)
])

n203 = np.array([
    -t203[1],
    t203[0]
])

d203 = B203 - A203

projection203 = np.dot(d203, n203)

print("\nCiglica 203 - kruznica S283-S283a")
print(f"Duzina tetive: {np.linalg.norm(d203):.6f} m")
print(f"Projekcija na levu normalu: {projection203:+.6f} m")

if projection203 > 0:
    R203 = np.dot(d203, d203) / (2 * projection203)

    center203 = A203 + R203 * n203

    radius_vector203 = B203 - center203

    tangent_end203 = np.array([
        -radius_vector203[1],
        radius_vector203[0]
    ]) / R203

    exit_angle203 = np.degrees(
        np.arctan2(tangent_end203[1], tangent_end203[0])
    ) % 360

    turn203 = (exit_angle203 - angle202) % 360

    print(f"Radijus: {R203:.6f} m")
    print(f"Izlazna tangenta: {exit_angle203:.6f}°")
    print(f"Promena pravca: {turn203:.6f}°")
    print(f"R >= 4.5 m: {R203 >= 4.5}")
else:
    print("Nema odgovarajuceg levog kruznog luka.")

# Ciglica 204 - potrebna ulazna tangenta za R4.5

A204 = sat_points[2]
B204 = sat_points[3]

R204 = 4.5

d204 = B204 - A204
L204 = np.linalg.norm(d204)

mid204 = (A204 + B204) / 2

normal204 = np.array([
    -d204[1],
    d204[0]
]) / L204

h204 = np.sqrt(R204**2 - (L204 / 2)**2)

center204 = mid204 + h204 * normal204

radial_start204 = A204 - center204

tangent_start204 = np.array([
    -radial_start204[1],
    radial_start204[0]
]) / R204

angle_start204 = np.degrees(
    np.arctan2(
        tangent_start204[1],
        tangent_start204[0]
    )
) % 360

difference204 = (
    angle_start204 - angle202 + 180
) % 360 - 180

turn204 = np.degrees(
    2 * np.arcsin(L204 / (2 * R204))
)

print("\nCiglica 204 - kruzni luk R4.5")

print(f"Centar: {center204}")
print(f"Potrebna ulazna tangenta: {angle_start204:.6f}°")
print(f"Postojeca tangenta: {angle202:.6f}°")
print(f"Potrebna korekcija: {difference204:+.6f}°")
print(f"Ugao kruznog luka: {turn204:.6f}°")

# Ciglica 205 - S282 do S283, ciljna tangenta

A205 = sat_points[1]
B205 = sat_points[2]

start205 = np.radians(theta0_187)
end205 = np.radians(angle_start204)

turn205 = (end205 - start205) % (2 * np.pi)

t205 = np.array([
    np.cos(start205),
    np.sin(start205)
])

n205 = np.array([
    -t205[1],
    t205[0]
])

R205 = 4.5

arc205 = R205 * (
    np.sin(turn205) * t205
    + (1 - np.cos(turn205)) * n205
)

actual205 = B205 - A205

difference205 = actual205 - arc205

print("\nCiglica 205 - potrebna geometrija")

print(f"Promena pravca: {np.degrees(turn205):.6f}°")
print(f"Stvarna tetiva: {np.linalg.norm(actual205):.6f} m")
print(f"Tetiva luka R4.5: {np.linalg.norm(arc205):.6f} m")
print(f"Razlika X: {difference205[0]:+.6f} m")
print(f"Razlika Y: {difference205[1]:+.6f} m")
print(f"Ukupna razlika: {np.linalg.norm(difference205):.6f} m")

# Ciglica 206 - neophodan uslov Rmin >= 4.5

bisector206 = start205 + turn205 / 2

b206 = np.array([
    np.cos(bisector206),
    np.sin(bisector206)
])

actual_projection206 = np.dot(actual205, b206)

minimum_projection206 = (
    2 * R205 * np.sin(turn205 / 2)
)

reserve206 = (
    actual_projection206 - minimum_projection206
)

radius_limit206 = (
    actual_projection206
    / (2 * np.sin(turn205 / 2))
)

print("\nCiglica 206 - geometrijski uslov")

print(
    f"Stvarna projekcija: "
    f"{actual_projection206:.6f} m"
)

print(
    f"Minimalna projekcija: "
    f"{minimum_projection206:.6f} m"
)

print(f"Rezerva: {reserve206:+.6f} m")

print(
    f"Gornja granica Rmin: "
    f"{radius_limit206:.6f} m"
)

print(
    "Uslov zadovoljen:",
    reserve206 >= -1e-9
)

# Ciglica 207 - dozvoljena zavrsna tangenta u S283

print("\nCiglica 207 - granica zavrsne tangente")

for end_angle in np.arange(145.0, 181.0, 5.0):

    turn = np.radians(
        (end_angle - theta0_187) % 360
    )

    bisector = (
        np.radians(theta0_187) + turn / 2
    )

    b = np.array([
        np.cos(bisector),
        np.sin(bisector)
    ])

    actual = np.dot(
        sat_points[2] - sat_points[1],
        b
    )

    minimum = 2 * 4.5 * np.sin(turn / 2)

    reserve = actual - minimum

    print(
        f"Tangenta={end_angle:6.1f}° | "
        f"rezerva={reserve:+.4f} m | "
        f"uslov={reserve >= -1e-9}"
    )

    # Ciglica 208 - precizna granica tangente S283

def reserve208(end_angle):
    turn = np.radians(
        end_angle - theta0_187
    )

    bisector = (
        np.radians(theta0_187) + turn / 2
    )

    b = np.array([
        np.cos(bisector),
        np.sin(bisector)
    ])

    actual = np.dot(
        sat_points[2] - sat_points[1],
        b
    )

    minimum = 2 * 4.5 * np.sin(turn / 2)

    return actual - minimum


low208 = 170.0
high208 = 175.0

for _ in range(60):
    mid208 = (low208 + high208) / 2

    if reserve208(mid208) >= 0:
        low208 = mid208
    else:
        high208 = mid208

limit208 = (low208 + high208) / 2

print("\nCiglica 208 - granicna tangenta")

print(f"Granicna tangenta: {limit208:.9f}°")
print(f"Promena od pocetne: {limit208 - theta0_187:.9f}°")
print(f"Rezerva na granici: {reserve208(limit208):+.12f} m")

print(
    f"Razlika do tangente iz Ciglice 204: "
    f"{angle_start204 - limit208:+.6f}°"
)

# Ciglica 209 - S283 do S283a sa granicnom tangentom

A209 = sat_points[2]
B209 = sat_points[3]

alpha209 = np.radians(limit208)

t209 = np.array([
    np.cos(alpha209),
    np.sin(alpha209)
])

n209 = np.array([
    -t209[1],
    t209[0]
])

d209 = B209 - A209

projection209 = np.dot(d209, n209)

R209 = (
    np.dot(d209, d209)
    / (2 * projection209)
)

center209 = A209 + R209 * n209

radial_end209 = B209 - center209

tangent_end209 = np.array([
    -radial_end209[1],
    radial_end209[0]
]) / R209

exit_angle209 = np.degrees(
    np.arctan2(
        tangent_end209[1],
        tangent_end209[0]
    )
) % 360

turn209 = (exit_angle209 - limit208) % 360

print("\nCiglica 209 - nastavak iz S283")

print(f"Pocetna tangenta: {limit208:.6f}°")
print(f"Radijus kruznice: {R209:.6f} m")
print(f"Izlazna tangenta: {exit_angle209:.6f}°")
print(f"Promena pravca: {turn209:.6f}°")
print(f"R >= 4.5 m: {R209 >= 4.5}")

# Ciglica 210 - lokalna geometrija S283-S283a

forward210 = np.dot(d209, t209)
left210 = np.dot(d209, n209)

chord_angle210 = np.degrees(
    np.arctan2(left210, forward210)
)

print("\nCiglica 210 - lokalna geometrija")

print(f"Uzduzni pomeraj: {forward210:+.6f} m")
print(f"Poprecni pomeraj ulevo: {left210:+.6f} m")
print(f"Ugao tetive prema tangenti: {chord_angle210:+.6f}°")
print(f"Duzina tetive: {np.linalg.norm(d209):.6f} m")

# Ciglica 211 - pravac pa kruznica R4.5

R211 = 4.5

x211 = forward210
y211 = left210

cos211 = 1.0 - y211 / R211

theta211 = np.arccos(cos211)

a211 = x211 - R211 * np.sin(theta211)

print("\nCiglica 211 - pravac + kruznica")

print(f"Ugao luka: {np.degrees(theta211):.6f}°")
print(f"Pocetni pravac: {a211:+.6f} m")
print(f"Duzina luka: {R211 * theta211:.6f} m")
print(f"Ukupna duzina: {a211 + R211 * theta211:.6f} m")
print(f"Geometrijski prihvatljivo: {a211 >= 0}")

# Ciglica 212 - kruznica R4.5 pa pravac

R212 = 4.5
x212 = forward210
y212 = left210

D212 = np.hypot(x212, R212 - y212)

phi212 = np.arctan2(
    R212 - y212,
    x212
)

print("\nCiglica 212 - kruznica + pravac")
print(f"Pomocna duzina D: {D212:.6f} m")

if D212 < R212:
    print("Nema realnog resenja za ovaj model.")
else:
    beta212 = np.arcsin(R212 / D212)

    for theta212 in [
        beta212 - phi212,
        np.pi - beta212 - phi212
    ]:
        if not (0 <= theta212 <= np.pi):
            continue

        b212 = (
            x212 * np.cos(theta212)
            + y212 * np.sin(theta212)
            - R212 * np.sin(theta212)
        )

        print(
            f"Ugao={np.degrees(theta212):.6f}° | "
            f"pravac={b212:+.6f} m | "
            f"OK={b212 >= -1e-9}"
        )

# Ciglica 213 - polozaj S283a prema granicnoj kruznici

R213 = 4.5

center213 = A209 + R213 * n209

distance213 = np.linalg.norm(
    B209 - center213
)

radial_difference213 = distance213 - R213

print("\nCiglica 213 - granicna kruznica")

print(f"Centar: {center213}")
print(f"Udaljenost S283a od centra: {distance213:.6f} m")
print(f"Radijalna razlika: {radial_difference213:+.6f} m")
print(f"S283a unutar kruznice: {distance213 < R213}")

# Ciglica 214 - geometrija cele serpentine

P214 = sat_points[1:5]

segments214 = np.diff(P214, axis=0)

lengths214 = np.linalg.norm(
    segments214, axis=1
)

headings214 = np.degrees(
    np.arctan2(
        segments214[:, 1],
        segments214[:, 0]
    )
)

headings_unwrapped214 = np.degrees(
    np.unwrap(np.radians(headings214))
)

turns214 = np.diff(headings_unwrapped214)

print("\nCiglica 214 - cela serpentina")

for i, length in enumerate(lengths214):
    print(
        f"{names[i+1]}-{names[i+2]}: "
        f"{length:.6f} m | "
        f"pravac={headings_unwrapped214[i]:.6f}°"
    )

print(
    f"Ukupna duzina polilinije: "
    f"{np.sum(lengths214):.6f} m"
)

print(
    f"Direktna tetiva S282-S284: "
    f"{np.linalg.norm(P214[-1] - P214[0]):.6f} m"
)

print(
    f"Promene pravaca polilinije: "
    f"{turns214}"
)

print(
    f"Sve promene ulevo: "
    f"{np.all(turns214 > 0)}"
)

# Ciglica 215 - provera numerickog optimizatora

import scipy
from scipy.optimize import minimize
from scipy.integrate import cumulative_trapezoid

print("\nCiglica 215 - SciPy")

print(f"SciPy verzija: {scipy.__version__}")
print(f"Optimizator minimize: {callable(minimize)}")
print(
    "Numericka integracija dostupna:",
    callable(cumulative_trapezoid)
)

print(f"Maksimalna zakrivljenost: {1 / 4.5:.9f} 1/m")

# Ciglica 216 - pocetna numericka putanja

N216 = 100
L216 = 15.0

theta_start216 = np.radians(theta0_187)
theta_turn216 = theta187

s216 = np.linspace(0.0, L216, N216 + 1)

kappa216 = theta_turn216 / L216

theta216 = theta_start216 + kappa216 * s216

x216 = A187[0] + cumulative_trapezoid(
    np.cos(theta216), s216, initial=0
)

y216 = A187[1] + cumulative_trapezoid(
    np.sin(theta216), s216, initial=0
)

end216 = np.array([x216[-1], y216[-1]])

print("\nCiglica 216 - pocetna putanja")

print(f"Duzina: {L216:.6f} m")
print(f"Zakrivljenost: {kappa216:.9f} 1/m")
print(f"Radijus: {1 / kappa216:.6f} m")
print(f"Krajnja greska: {np.linalg.norm(end216 - B187):.6f} m")
print(f"R >= 4.5: {1 / kappa216 >= 4.5}")

# Ciglica 217 - optimalna duzina kruznog luka

from scipy.optimize import minimize_scalar

Lmin217 = 4.5 * theta187

def endpoint_error217(L):
    R = L / theta187

    displacement = R * (
        np.sin(theta187) * t190
        + (1 - np.cos(theta187)) * n190
    )

    endpoint = A187 + displacement

    return np.linalg.norm(endpoint - B187)


result217 = minimize_scalar(
    endpoint_error217,
    bounds=(Lmin217, 25.0),
    method="bounded",
    options={"xatol": 1e-12}
)

Lbest217 = result217.x
Rbest217 = Lbest217 / theta187

print("\nCiglica 217 - optimalni kruzni luk")

print(f"Minimalna dozvoljena duzina: {Lmin217:.6f} m")
print(f"Optimalna duzina: {Lbest217:.6f} m")
print(f"Optimalni radijus: {Rbest217:.6f} m")
print(f"Najmanja krajnja greska: {result217.fun:.6f} m")
print(f"Optimizacija uspesna: {result217.success}")

# Ciglica 218 - prostor za promenljivu zakrivljenost

KMAX218 = 1.0 / 4.5

print("\nCiglica 218 - rezerva zakrivljenosti")

for L in [14.75, 15.0, 15.5, 16.0, 17.0, 18.0]:

    k0 = theta187 / L

    amplitude_max = min(
        k0,
        KMAX218 - k0
    )

    print(
        f"L={L:5.2f} m | "
        f"k0={k0:.6f} | "
        f"R0={1/k0:.3f} m | "
        f"amax={amplitude_max:.6f}"
    )

# Ciglica 219 - sinusna promenljiva zakrivljenost

L219 = 16.0
N219 = 2000

s219 = np.linspace(0.0, L219, N219 + 1)

k0_219 = theta187 / L219
amax219 = min(k0_219, 1 / 4.5 - k0_219)

print("\nCiglica 219 - sinusna zakrivljenost")

for factor in [-1.0, -0.5, 0.0, 0.5, 1.0]:

    amplitude = factor * amax219

    kappa = (
        k0_219
        + amplitude * np.sin(2 * np.pi * s219 / L219)
    )

    theta = (
        np.radians(theta0_187)
        + cumulative_trapezoid(
            kappa, s219, initial=0
        )
    )

    x = A187[0] + cumulative_trapezoid(
        np.cos(theta), s219, initial=0
    )

    y = A187[1] + cumulative_trapezoid(
        np.sin(theta), s219, initial=0
    )

    endpoint = np.array([x[-1], y[-1]])

    error = np.linalg.norm(endpoint - B187)

    print(
        f"faktor={factor:+.1f} | "
        f"greska={error:.6f} m | "
        f"kmin={np.min(kappa):.6f} | "
        f"kmax={np.max(kappa):.6f} | "
        f"Rmin={1/np.max(kappa):.6f} m"
    )

# Ciglica 220 - pretraga duzine i amplitude

best220 = None

for L in np.linspace(14.75, 18.0, 66):

    s = np.linspace(0.0, L, 1001)

    k0 = theta187 / L

    amax = min(
        k0,
        1 / 4.5 - k0
    )

    for factor in np.linspace(-1.0, 1.0, 41):

        amplitude = factor * amax

        kappa = (
            k0
            + amplitude * np.sin(2 * np.pi * s / L)
        )

        theta = (
            np.radians(theta0_187)
            + cumulative_trapezoid(
                kappa, s, initial=0
            )
        )

        x = A187[0] + cumulative_trapezoid(
            np.cos(theta), s, initial=0
        )

        y = A187[1] + cumulative_trapezoid(
            np.sin(theta), s, initial=0
        )

        error = np.linalg.norm(
            np.array([x[-1], y[-1]]) - B187
        )

        if best220 is None or error < best220[0]:
            best220 = (
                error,
                L,
                factor,
                amplitude,
                np.max(kappa)
            )

print("\nCiglica 220 - najbolji sinusni model")

print(f"Najmanja greska: {best220[0]:.6f} m")
print(f"Optimalna duzina: {best220[1]:.6f} m")
print(f"Faktor amplitude: {best220[2]:+.3f}")
print(f"Amplituda: {best220[3]:+.9f} 1/m")
print(f"Minimalni radijus: {1/best220[4]:.6f} m")

# Ciglica 221 - odstupanja optimalnog sinusnog modela

L221 = best220[1]
amplitude221 = best220[3]

s221 = np.linspace(0.0, L221, 3001)

kappa221 = (
    theta187 / L221
    + amplitude221 * np.sin(2 * np.pi * s221 / L221)
)

theta221 = (
    np.radians(theta0_187)
    + cumulative_trapezoid(
        kappa221, s221, initial=0
    )
)

x221 = A187[0] + cumulative_trapezoid(
    np.cos(theta221), s221, initial=0
)

y221 = A187[1] + cumulative_trapezoid(
    np.sin(theta221), s221, initial=0
)

path221 = np.column_stack([x221, y221])

print("\nCiglica 221 - satelitska odstupanja")

for idx, name in [(2, "S283"), (3, "S283a")]:

    distances = np.linalg.norm(
        path221 - sat_points[idx],
        axis=1
    )

    nearest_idx = np.argmin(distances)

    print(
        f"{name}: "
        f"odstupanje={distances[nearest_idx]:.6f} m | "
        f"s={s221[nearest_idx]:.6f} m"
    )

print(
    f"Greska S284: "
    f"{np.linalg.norm(path221[-1] - B187):.6f} m"
)

print(
    f"Minimalni radijus: "
    f"{1 / np.max(kappa221):.6f} m"
)

# Ciglica 222 - potpisana bocna odstupanja

print("\nCiglica 222 - bocna odstupanja")

for idx, name in [
    (2, "S283"),
    (3, "S283a"),
    (4, "S284")
]:

    target = sat_points[idx]

    distances = np.linalg.norm(
        path221 - target,
        axis=1
    )

    nearest = np.argmin(distances)

    tangent = np.array([
        np.cos(theta221[nearest]),
        np.sin(theta221[nearest])
    ])

    delta = target - path221[nearest]

    lateral = (
        tangent[0] * delta[1]
        - tangent[1] * delta[0]
    )

    longitudinal = np.dot(tangent, delta)

    print(
        f"{name}: "
        f"bocno={lateral:+.6f} m | "
        f"uzduzno={longitudinal:+.6f} m | "
        f"s={s221[nearest]:.6f} m"
    )

# Ciglica 223 - drugi harmonik zakrivljenosti

L223 = best220[1]
a1_223 = best220[3]

s223 = np.linspace(0.0, L223, 3001)
k0_223 = theta187 / L223

print("\nCiglica 223 - drugi harmonik")

for a2 in [-0.006, -0.003, 0.0, 0.003, 0.006]:

    kappa = (
        k0_223
        + a1_223 * np.sin(2 * np.pi * s223 / L223)
        + a2 * np.sin(4 * np.pi * s223 / L223)
    )

    theta = (
        np.radians(theta0_187)
        + cumulative_trapezoid(
            kappa, s223, initial=0
        )
    )

    x = A187[0] + cumulative_trapezoid(
        np.cos(theta), s223, initial=0
    )

    y = A187[1] + cumulative_trapezoid(
        np.sin(theta), s223, initial=0
    )

    path = np.column_stack([x, y])

    errors = [
        np.min(np.linalg.norm(
            path - sat_points[idx], axis=1
        ))
        for idx in (2, 3)
    ]

    end_error = np.linalg.norm(path[-1] - B187)

    kmax = np.max(kappa)
    kmin = np.min(kappa)

    valid = (
        kmin >= -1e-10
        and kmax <= 1 / 4.5 + 1e-10
    )

    print(
        f"a2={a2:+.4f} | "
        f"S283={errors[0]:.4f} | "
        f"S283a={errors[1]:.4f} | "
        f"S284={end_error:.4f} | "
        f"Rmin={1/kmax:.4f} | "
        f"valid={valid}"
    )

    # Ciglica 224 - dva harmonika unutar ogranicenja

L224 = 15.25
s224 = np.linspace(0.0, L224, 2001)

k0_224 = theta187 / L224
KMAX224 = 1.0 / 4.5

print("\nCiglica 224 - dozvoljene kombinacije")

for f1 in [0.0, 0.25, 0.5, 0.75, 1.0]:

    a1 = f1 * (KMAX224 - k0_224)

    valid_a2 = []

    for a2 in np.linspace(-0.02, 0.02, 401):

        kappa = (
            k0_224
            + a1 * np.sin(2 * np.pi * s224 / L224)
            + a2 * np.sin(4 * np.pi * s224 / L224)
        )

        if (
            np.min(kappa) >= -1e-10
            and np.max(kappa) <= KMAX224 + 1e-10
        ):
            valid_a2.append(a2)

    if valid_a2:
        print(
            f"f1={f1:.2f} | "
            f"a1={a1:.6f} | "
            f"a2 od {min(valid_a2):+.6f} "
            f"do {max(valid_a2):+.6f}"
        )
    else:
        print(f"f1={f1:.2f} | nema dozvoljenih a2")

# Ciglica 225 - optimizacija dva harmonika

from scipy.optimize import minimize

L225 = 15.25
s225 = np.linspace(0.0, L225, 1001)

k0_225 = theta187 / L225
KMAX225 = 1.0 / 4.5

sin1_225 = np.sin(2 * np.pi * s225 / L225)
sin2_225 = np.sin(4 * np.pi * s225 / L225)


def evaluate225(coeffs):

    a1, a2 = coeffs

    kappa = (
        k0_225
        + a1 * sin1_225
        + a2 * sin2_225
    )

    theta = (
        np.radians(theta0_187)
        + cumulative_trapezoid(
            kappa, s225, initial=0
        )
    )

    x = A187[0] + cumulative_trapezoid(
        np.cos(theta), s225, initial=0
    )

    y = A187[1] + cumulative_trapezoid(
        np.sin(theta), s225, initial=0
    )

    path = np.column_stack((x, y))

    d283 = np.min(
        np.linalg.norm(path - sat_points[2], axis=1)
    )

    d283a = np.min(
        np.linalg.norm(path - sat_points[3], axis=1)
    )

    d284 = np.linalg.norm(path[-1] - B187)

    return d283, d283a, d284, kappa


def objective225(coeffs):

    d1, d2, d3, _ = evaluate225(coeffs)

    return d1**2 + d2**2 + d3**2


def constraints225(coeffs):

    _, _, _, kappa = evaluate225(coeffs)

    return np.concatenate((
        kappa,
        KMAX225 - kappa
    ))


result225 = minimize(
    objective225,
    x0=[0.0, 0.0],
    method="SLSQP",
    bounds=[(-0.02, 0.02), (-0.02, 0.02)],
    constraints=[{
        "type": "ineq",
        "fun": constraints225
    }],
    options={
        "ftol": 1e-10,
        "maxiter": 200
    }
)

d1, d2, d3, kappa225 = evaluate225(result225.x)

print("\nCiglica 225 - dva harmonika")

print(f"Optimizacija uspesna: {result225.success}")
print(f"a1: {result225.x[0]:+.9f}")
print(f"a2: {result225.x[1]:+.9f}")
print(f"S283: {d1:.6f} m")
print(f"S283a: {d2:.6f} m")
print(f"S284: {d3:.6f} m")
print(f"Ukupna greska E: {result225.fun:.6f} m²")
print(f"Minimalni radijus: {1 / np.max(kappa225):.6f} m")
print(f"Minimalna zakrivljenost: {np.min(kappa225):.9f}")

# Ciglica 226 - optimizacija duzine i dva harmonika

print("\nCiglica 226 - duzina i dva harmonika")

best226 = None

for L in np.arange(14.75, 18.001, 0.25):

    s = np.linspace(0.0, L, 501)

    k0 = theta187 / L

    sin1 = np.sin(2 * np.pi * s / L)
    sin2 = np.sin(4 * np.pi * s / L)

    def evaluate(coeffs):
        a1, a2 = coeffs

        kappa = k0 + a1 * sin1 + a2 * sin2

        theta = (
            np.radians(theta0_187)
            + cumulative_trapezoid(kappa, s, initial=0)
        )

        x = A187[0] + cumulative_trapezoid(
            np.cos(theta), s, initial=0
        )

        y = A187[1] + cumulative_trapezoid(
            np.sin(theta), s, initial=0
        )

        path = np.column_stack((x, y))

        d1 = np.min(np.linalg.norm(
            path - sat_points[2], axis=1
        ))

        d2 = np.min(np.linalg.norm(
            path - sat_points[3], axis=1
        ))

        d3 = np.linalg.norm(path[-1] - B187)

        return d1, d2, d3, kappa

    def objective(coeffs):
        d1, d2, d3, _ = evaluate(coeffs)
        return d1**2 + d2**2 + d3**2

    def constraints(coeffs):
        _, _, _, kappa = evaluate(coeffs)
        return np.concatenate((
            kappa,
            1 / 4.5 - kappa
        ))

    result = minimize(
        objective,
        x0=[0.0, 0.0],
        method="SLSQP",
        bounds=[(-0.05, 0.05), (-0.05, 0.05)],
        constraints=[{
            "type": "ineq",
            "fun": constraints
        }],
        options={
            "ftol": 1e-9,
            "maxiter": 150
        }
    )

    d1, d2, d3, kappa = evaluate(result.x)

    valid = (
        result.success
        and np.min(kappa) >= -1e-8
        and np.max(kappa) <= 1 / 4.5 + 1e-8
    )

    if valid:
        print(
            f"L={L:.2f} | "
            f"E={result.fun:.6f} | "
            f"S283={d1:.3f} | "
            f"S283a={d2:.3f} | "
            f"S284={d3:.3f}"
        )

        if best226 is None or result.fun < best226[0]:
            best226 = (
                result.fun, L,
                result.x.copy(),
                d1, d2, d3
            )

print("\nNajbolji kandidat:")

if best226 is not None:
    print(f"E: {best226[0]:.6f} m²")
    print(f"L: {best226[1]:.6f} m")
    print(f"a1: {best226[2][0]:+.9f}")
    print(f"a2: {best226[2][1]:+.9f}")
    print(f"S283: {best226[3]:.6f} m")
    print(f"S283a: {best226[4]:.6f} m")
    print(f"S284: {best226[5]:.6f} m")
else:
    print("Nema potvrdjenog dozvoljenog kandidata.")

# Ciglica 227 - osetljivost na pocetnu tangentu

print("\nCiglica 227 - pocetna tangenta")

for correction in [-6, -4, -2, 0, 2, 4, 6]:

    theta0 = np.radians(theta0_187 + correction)

    turn = (
        np.radians(theta1_187)
        - theta0
    ) % (2 * np.pi)

    R = 4.5

    tangent = np.array([
        np.cos(theta0),
        np.sin(theta0)
    ])

    normal = np.array([
        -np.sin(theta0),
        np.cos(theta0)
    ])

    endpoint = A187 + R * (
        np.sin(turn) * tangent
        + (1 - np.cos(turn)) * normal
    )

    error = np.linalg.norm(endpoint - B187)

    print(
        f"korekcija={correction:+3d} deg | "
        f"ugao={np.degrees(turn):.3f} deg | "
        f"greska S284={error:.6f} m"
    )

# Ciglica 228 - satelitske greske pri korekciji tangente

print("\nCiglica 228 - korekcija pocetne tangente")

for correction in [0, 2, 4, 6, 8]:

    theta0 = np.radians(theta0_187 + correction)

    turn = (
        np.radians(theta1_187) - theta0
    ) % (2 * np.pi)

    R = 4.5
    angles = np.linspace(0.0, turn, 2001)

    tangent = np.array([
        np.cos(theta0),
        np.sin(theta0)
    ])

    normal = np.array([
        -np.sin(theta0),
        np.cos(theta0)
    ])

    path = (
        A187[None, :]
        + R * np.sin(angles)[:, None] * tangent
        + R * (1 - np.cos(angles))[:, None] * normal
    )

    d283 = np.min(np.linalg.norm(
        path - sat_points[2], axis=1
    ))

    d283a = np.min(np.linalg.norm(
        path - sat_points[3], axis=1
    ))

    d284 = np.linalg.norm(path[-1] - B187)

    E = d283**2 + d283a**2 + d284**2

    print(
        f"korekcija={correction:+2d} deg | "
        f"S283={d283:.4f} | "
        f"S283a={d283a:.4f} | "
        f"S284={d284:.4f} | "
        f"E={E:.6f}"
    )

# Ciglica 229 - optimalna korekcija pocetne tangente

def evaluate229(correction):

    theta0 = np.radians(theta0_187 + correction)

    turn = (
        np.radians(theta1_187) - theta0
    ) % (2 * np.pi)

    R = 4.5
    angles = np.linspace(0.0, turn, 3001)

    tangent = np.array([
        np.cos(theta0),
        np.sin(theta0)
    ])

    normal = np.array([
        -np.sin(theta0),
        np.cos(theta0)
    ])

    path = (
        A187[None, :]
        + R * np.sin(angles)[:, None] * tangent
        + R * (1 - np.cos(angles))[:, None] * normal
    )

    d283 = np.min(np.linalg.norm(
        path - sat_points[2], axis=1
    ))

    d283a = np.min(np.linalg.norm(
        path - sat_points[3], axis=1
    ))

    d284 = np.linalg.norm(path[-1] - B187)

    E = d283**2 + d283a**2 + d284**2

    return E, d283, d283a, d284


result229 = minimize_scalar(
    lambda correction: evaluate229(correction)[0],
    bounds=(0.0, 8.0),
    method="bounded",
    options={"xatol": 1e-9}
)

correction229 = result229.x

E229, d1, d2, d3 = evaluate229(correction229)

print("\nCiglica 229 - optimalna korekcija")

print(f"Korekcija: {correction229:+.6f} deg")
print(f"Nova pocetna tangenta: {theta0_187 + correction229:.6f} deg")
print(f"S283: {d1:.6f} m")
print(f"S283a: {d2:.6f} m")
print(f"S284: {d3:.6f} m")
print(f"Ukupna greska E: {E229:.6f} m²")
print(f"Optimizacija uspesna: {result229.success}")

# Ciglica 230 - geometrija prilaza S281-S282

P281 = sat_points[0]
P282 = sat_points[1]
P283 = sat_points[2]

v_in = P282 - P281
v_out = P283 - P282

L_in = np.linalg.norm(v_in)
L_out = np.linalg.norm(v_out)

angle_in = np.degrees(
    np.arctan2(v_in[1], v_in[0])
) % 360

angle_out = np.degrees(
    np.arctan2(v_out[1], v_out[0])
) % 360

def signed_angle_diff(a, b):
    return (b - a + 180) % 360 - 180

print("\nCiglica 230 - prilaz serpentini")

print(f"S281-S282 duzina: {L_in:.6f} m")
print(f"S281-S282 pravac: {angle_in:.6f} deg")
print(f"S282-S283 duzina: {L_out:.6f} m")
print(f"S282-S283 pravac: {angle_out:.6f} deg")

print(
    f"Promena pravca segmenata: "
    f"{signed_angle_diff(angle_in, angle_out):+.6f} deg"
)

print(
    f"Razlika do nove tangente: "
    f"{signed_angle_diff(angle_in, theta0_187 + correction229):+.6f} deg"
)

print(
    f"Razlika do stare tangente: "
    f"{signed_angle_diff(angle_in, theta0_187):+.6f} deg"
)
# Ciglica 231 - kruzni prilaz do S282

chord231 = sat_points[1] - sat_points[0]

L231 = np.linalg.norm(chord231)

heading231 = np.degrees(
    np.arctan2(chord231[1], chord231[0])
)

end_heading231 = theta0_187 + correction229

start_heading231 = (
    2 * heading231 - end_heading231
)

turn231 = np.radians(
    end_heading231 - start_heading231
)

R231 = L231 / (
    2 * np.sin(abs(turn231) / 2)
)

arc_length231 = R231 * abs(turn231)

print("\nCiglica 231 - kruzni prilaz")

print(f"Tetiva: {L231:.6f} m")
print(f"Pravac tetive: {heading231:.6f} deg")
print(f"Pocetna tangenta: {start_heading231:.6f} deg")
print(f"Zavrsna tangenta: {end_heading231:.6f} deg")
print(f"Ukupno skretanje: {np.degrees(turn231):+.6f} deg")
print(f"Radijus prilaza: {R231:.6f} m")
print(f"Duzina luka: {arc_length231:.6f} m")
print(f"R >= 4.5: {R231 >= 4.5}")






# Ciglica 232 - zakrivljenost na spoju S282

k_approach232 = 1.0 / R231
k_hairpin232 = 1.0 / 4.5

delta_k232 = k_hairpin232 - k_approach232

ratio232 = k_hairpin232 / k_approach232

print("\nCiglica 232 - spoj S282")

print(f"Zakrivljenost prilaza: {k_approach232:.9f} 1/m")
print(f"Zakrivljenost serpentine: {k_hairpin232:.9f} 1/m")
print(f"Razlika zakrivljenosti: {delta_k232:.9f} 1/m")
print(f"Odnos zakrivljenosti: {ratio232:.3f}")

print(f"G1 spoj moguc: {True}")
print(f"G2 spoj bez prelaza: {abs(delta_k232) < 1e-9}")

# Ciglica 233 - duzina prelaza zakrivljenosti

k0_233 = 1.0 / R231
k1_233 = 1.0 / 4.5

print("\nCiglica 233 - klotoidni prelaz")

for L in [0.5, 1.0, 2.0, 3.0, 4.0, 5.0]:

    delta_theta = 0.5 * (k0_233 + k1_233) * L

    delta_deg = np.degrees(delta_theta)

    gradient = (k1_233 - k0_233) / L

    print(
        f"L={L:.1f} m | "
        f"promena pravca={delta_deg:.6f} deg | "
        f"dk/ds={gradient:.6f} 1/m²"
    )

# Ciglica 234 - polozaj kraja klotoidnog prelaza

print("\nCiglica 234 - polozaj klotoide")

k0_234 = 1.0 / R231
k1_234 = 1.0 / 4.5

theta0_234 = np.radians(
    theta0_187 + correction229
)

for L in [0.5, 1.0, 2.0, 3.0, 4.0, 5.0]:

    s = np.linspace(0.0, L, 2001)

    gradient = (k1_234 - k0_234) / L

    theta = (
        theta0_234
        + k0_234 * s
        + 0.5 * gradient * s**2
    )

    x = A187[0] + cumulative_trapezoid(
        np.cos(theta), s, initial=0
    )

    y = A187[1] + cumulative_trapezoid(
        np.sin(theta), s, initial=0
    )

    endpoint = np.array([x[-1], y[-1]])

    distance = np.linalg.norm(
        endpoint - sat_points[2]
    )

    print(
        f"L={L:.1f} m | "
        f"do S283={distance:.6f} m | "
        f"zavrsna tangenta={np.degrees(theta[-1]) % 360:.6f} deg"
    )

# Ciglica 235 - optimalna duzina klotoide do S283

def evaluate235(L):

    s = np.linspace(0.0, L, 2001)

    gradient = (k1_234 - k0_234) / L

    theta = (
        theta0_234
        + k0_234 * s
        + 0.5 * gradient * s**2
    )

    x = A187[0] + cumulative_trapezoid(
        np.cos(theta), s, initial=0
    )

    y = A187[1] + cumulative_trapezoid(
        np.sin(theta), s, initial=0
    )

    endpoint = np.array([x[-1], y[-1]])

    return np.linalg.norm(endpoint - sat_points[2])


result235 = minimize_scalar(
    evaluate235,
    bounds=(3.0, 5.0),
    method="bounded",
    options={"xatol": 1e-10}
)

L235 = result235.x

theta_end235 = (
    theta0_234
    + 0.5 * (k0_234 + k1_234) * L235
)

print("\nCiglica 235 - optimalna klotoida")

print(f"Optimalna duzina: {L235:.9f} m")
print(f"Odstupanje S283: {result235.fun:.9f} m")
print(f"Zavrsna tangenta: {np.degrees(theta_end235) % 360:.6f} deg")
print(f"Pocetni radijus: {1/k0_234:.6f} m")
print(f"Zavrsni radijus: {1/k1_234:.6f} m")
print(f"Optimizacija uspesna: {result235.success}")

# Ciglica 236 - nastavak klotoide kruznim lukom R4.5

L236 = L235
s236 = np.linspace(0.0, L236, 3001)

gradient236 = (k1_234 - k0_234) / L236

theta236 = (
    theta0_234
    + k0_234 * s236
    + 0.5 * gradient236 * s236**2
)

x236 = A187[0] + cumulative_trapezoid(
    np.cos(theta236), s236, initial=0
)

y236 = A187[1] + cumulative_trapezoid(
    np.sin(theta236), s236, initial=0
)

P236 = np.array([x236[-1], y236[-1]])
theta_end236 = theta236[-1]

R236 = 4.5

t236 = np.array([
    np.cos(theta_end236),
    np.sin(theta_end236)
])

n236 = np.array([
    -np.sin(theta_end236),
    np.cos(theta_end236)
])

angles236 = np.linspace(0.0, np.pi, 3001)

arc236 = (
    P236[None, :]
    + R236 * np.sin(angles236)[:, None] * t236
    + R236 * (1 - np.cos(angles236))[:, None] * n236
)

distances236 = np.linalg.norm(
    arc236 - sat_points[3],
    axis=1
)

idx236 = np.argmin(distances236)

print("\nCiglica 236 - nastavak prema S283a")

print(f"Odstupanje S283: {np.linalg.norm(P236 - sat_points[2]):.6f} m")
print(f"Najmanje odstupanje S283a: {distances236[idx236]:.6f} m")
print(f"Ugao kruznog luka: {np.degrees(angles236[idx236]):.6f} deg")
print(f"Tangenta kod S283a: {(np.degrees(theta_end236 + angles236[idx236])) % 360:.6f} deg")
print(f"Radijus nastavka: {R236:.6f} m")

# Ciglica 237 - lokalna geometrija posle klotoide

target237 = sat_points[3]

delta237 = target237 - P236

forward237 = np.dot(delta237, t236)
left237 = np.dot(delta237, n236)

bearing237 = np.degrees(
    np.arctan2(left237, forward237)
)

center237 = P236 + R236 * n236

distance_center237 = np.linalg.norm(
    target237 - center237
)

print("\nCiglica 237 - geometrija prema S283a")

print(f"Uzduzno: {forward237:.6f} m")
print(f"Bocno (levo +): {left237:+.6f} m")
print(f"Rastojanje: {np.linalg.norm(delta237):.6f} m")
print(f"Relativni pravac: {bearing237:+.6f} deg")
print(f"Rastojanje do centra R4.5: {distance_center237:.6f} m")
print(f"Razlika od R4.5: {distance_center237 - R236:+.6f} m")

# Ciglica 238 - radijus kruznice kroz S283a

x238 = forward237
y238 = left237

R238 = (x238**2 + y238**2) / (2 * y238)

turn238 = 2 * np.degrees(
    np.arctan2(y238, x238)
)

k238 = 1.0 / R238

print("\nCiglica 238 - kruznica kroz S283a")

print(f"Potreban radijus: {R238:.6f} m")
print(f"Potrebna zakrivljenost: {k238:.9f} 1/m")
print(f"Ugao kruznog luka: {turn238:.6f} deg")
print(f"R >= 4.5: {R238 >= 4.5}")
print(f"Razlika radijusa: {R238 - 4.5:+.6f} m")

# Ciglica 239 - potrebna tangenta u S283

P239 = sat_points[2]
Q239 = sat_points[3]

v239 = Q239 - P239
d239 = np.linalg.norm(v239)

bearing239 = np.degrees(
    np.arctan2(v239[1], v239[0])
) % 360

R239 = 4.5

half_turn239 = np.degrees(
    np.arcsin(d239 / (2 * R239))
)

start239 = (
    bearing239 - half_turn239
) % 360

end239 = (
    bearing239 + half_turn239
) % 360

difference239 = (
    start239 - np.degrees(theta_end236) + 180
) % 360 - 180

print("\nCiglica 239 - tangenta u S283")

print(f"Tetiva S283-S283a: {d239:.6f} m")
print(f"Pravac tetive: {bearing239:.6f} deg")
print(f"Potrebna pocetna tangenta: {start239:.6f} deg")
print(f"Zavrsna tangenta luka: {end239:.6f} deg")
print(f"Trenutna tangenta klotoide: {np.degrees(theta_end236) % 360:.6f} deg")
print(f"Potrebna korekcija: {difference239:+.6f} deg")
print(f"Ugao skretanja: {2 * half_turn239:.6f} deg")

# Ciglica 240 - ostvarivost tangente u S283

theta_start240 = np.radians(
    theta0_187 + correction229
)

theta_end240 = np.radians(start239)

turn240 = (
    theta_end240 - theta_start240
) % (2 * np.pi)

v240 = sat_points[2] - sat_points[1]

t240 = np.array([
    np.cos(theta_start240),
    np.sin(theta_start240)
])

projection240 = np.dot(v240, t240)

R240 = 4.5

minimum_projection240 = (
    R240 * np.sin(turn240)
)

deficit240 = (
    projection240 - minimum_projection240
)

print("\nCiglica 240 - ostvarivost tangente")

print(f"Ukupno skretanje: {np.degrees(turn240):.6f} deg")
print(f"Stvarna projekcija: {projection240:.6f} m")
print(f"Minimalna projekcija: {minimum_projection240:.6f} m")
print(f"Razlika: {deficit240:+.6f} m")
print(f"Uslov ispunjen: {deficit240 >= -1e-9}")

# Ciglica 241 - lokalni polozaj S283

n241 = np.array([
    -t240[1],
    t240[0]
])

actual_x241 = np.dot(v240, t240)
actual_y241 = np.dot(v240, n241)

circle_x241 = R240 * np.sin(turn240)
circle_y241 = R240 * (1 - np.cos(turn240))

print("\nCiglica 241 - lokalni polozaj S283")

print(f"Stvarno uzduzno: {actual_x241:.6f} m")
print(f"Stvarno bocno: {actual_y241:+.6f} m")

print(f"Kruznica R4.5 uzduzno: {circle_x241:.6f} m")
print(f"Kruznica R4.5 bocno: {circle_y241:+.6f} m")

print(
    f"Razlika uzduzno: "
    f"{actual_x241 - circle_x241:+.6f} m"
)

print(
    f"Razlika bocno: "
    f"{actual_y241 - circle_y241:+.6f} m"
)

print(
    f"Ukupno odstupanje: "
    f"{np.hypot(actual_x241-circle_x241, actual_y241-circle_y241):.6f} m"
)

# Ciglica 242 - neophodan uslov bocnog pomeranja

RMIN242 = 4.5

turn242 = turn240

y_actual242 = actual_y241

y_min242 = RMIN242 * (1 - np.cos(turn242))

deficit242 = y_actual242 - y_min242

print("\nCiglica 242 - granica bocnog pomeranja")

print(f"Ukupno skretanje: {np.degrees(turn242):.6f} deg")
print(f"Stvarno bocno pomeranje: {y_actual242:.6f} m")
print(f"Minimalno dozvoljeno: {y_min242:.6f} m")
print(f"Razlika: {deficit242:+.6f} m")
print(f"Uslov ispunjen: {deficit242 >= -1e-9}")

if y_min242 > 0:
    R_upper242 = y_actual242 / (
        1 - np.cos(turn242)
    )
    print(f"Najveci moguci Rmin po ovom uslovu: {R_upper242:.6f} m")

# Ciglica 243 - provera postojece zavrsne tangente

theta_start243 = theta_start240
theta_end243 = theta_end236

turn243 = (
    theta_end243 - theta_start243
) % (2 * np.pi)

y_actual243 = actual_y241

y_min243 = R240 * (
    1 - np.cos(turn243)
)

x_min243 = R240 * np.sin(turn243)

print("\nCiglica 243 - postojeca klotoida")

print(
    f"Skretanje: "
    f"{np.degrees(turn243):.6f} deg"
)

print(
    f"Stvarno bocno: "
    f"{y_actual243:.6f} m"
)

print(
    f"Minimalno bocno: "
    f"{y_min243:.6f} m"
)

print(
    f"Rezerva bocno: "
    f"{y_actual243 - y_min243:+.6f} m"
)

print(
    f"Stvarno uzduzno: "
    f"{actual_x241:.6f} m"
)

print(
    f"Minimalno uzduzno: "
    f"{x_min243:.6f} m"
)

print(
    f"Oba neophodna uslova: "
    f"{y_actual243 >= y_min243 - 1e-9 and actual_x241 >= x_min243 - 1e-9}"
)

# Ciglica 244 - granica dostiznosti S283a

x244 = forward237
y244 = left237

Rmin244 = 4.5

R_required244 = (
    x244**2 + y244**2
) / (2 * y244)

k_required244 = 1.0 / R_required244
k_max244 = 1.0 / Rmin244

print("\nCiglica 244 - dostiznost S283a")

print(f"Uzduzno: {x244:.6f} m")
print(f"Bocno: {y244:.6f} m")

print(
    f"Radijus kruznice kroz cilj: "
    f"{R_required244:.6f} m"
)

print(
    f"Potrebna zakrivljenost kruznice: "
    f"{k_required244:.9f} 1/m"
)

print(
    f"Dozvoljena maksimalna zakrivljenost: "
    f"{k_max244:.9f} 1/m"
)

print(
    f"Kruznica zadovoljava Rmin: "
    f"{R_required244 >= Rmin244}"
)

# Ciglica 245 - polozaj cilja u odnosu na granicni disk

x245 = forward237
y245 = left237
R245 = 4.5

disk_value245 = (
    x245**2
    + (y245 - R245)**2
    - R245**2
)

distance_center245 = np.hypot(
    x245, y245 - R245
)

print("\nCiglica 245 - granicni disk R4.5")

print(f"Rastojanje do centra: {distance_center245:.6f} m")
print(f"Radijus granice: {R245:.6f} m")
print(f"Disk izraz: {disk_value245:+.6f} m2")
print(f"Cilj unutar diska: {disk_value245 < 0}")
print(f"Cilj na granici: {abs(disk_value245) < 1e-9}")
print(f"Cilj izvan diska: {disk_value245 > 0}")

# Ciglica 246 - dostiznost S283a direktno iz S282

start246 = sat_points[1]
target246 = sat_points[3]

delta246 = target246 - start246

t246 = t240
n246 = np.array([-t246[1], t246[0]])

x246 = np.dot(delta246, t246)
y246 = np.dot(delta246, n246)

R246 = 4.5

center_distance246 = np.hypot(
    x246, y246 - R246
)

disk246 = (
    x246**2
    + (y246 - R246)**2
    - R246**2
)

print("\nCiglica 246 - S282 prema S283a")

print(f"Uzduzno: {x246:.6f} m")
print(f"Bocno: {y246:+.6f} m")
print(f"Rastojanje do centra: {center_distance246:.6f} m")
print(f"Disk izraz: {disk246:+.6f} m2")
print(f"Cilj izvan diska: {disk246 > 0}")

# Ciglica 247 - granicna pocetna tangenta u S282

from scipy.optimize import brentq

P247 = sat_points[1]
Q247 = sat_points[3]

v247 = Q247 - P247
R247 = 4.5

theta_ref247 = theta0_187 + correction229

def disk_for_angle247(angle_deg):
    a = np.radians(angle_deg)

    t = np.array([np.cos(a), np.sin(a)])
    n = np.array([-np.sin(a), np.cos(a)])

    x = np.dot(v247, t)
    y = np.dot(v247, n)

    return x*x + (y - R247)**2 - R247**2

angles247 = np.linspace(
    theta_ref247 - 60,
    theta_ref247 + 60,
    1201
)

roots247 = []

for a, b in zip(angles247[:-1], angles247[1:]):
    fa = disk_for_angle247(a)
    fb = disk_for_angle247(b)

    if fa * fb < 0:
        roots247.append(
            brentq(disk_for_angle247, a, b)
        )

print("\nCiglica 247 - granicna tangenta S282")

print(f"Postojeca tangenta: {theta_ref247:.6f} deg")
print(f"Postojeci disk izraz: {disk_for_angle247(theta_ref247):+.6f} m2")

for angle in roots247:
    print(f"Granicna tangenta: {angle:.6f} deg")
    print(f"Korekcija: {angle - theta_ref247:+.6f} deg")

print(f"Broj granicnih resenja: {len(roots247)}")

# Ciglica 248 - novi kruzni prilaz S281-S282

P248 = sat_points[0]
Q248 = sat_points[1]

v248 = Q248 - P248
d248 = np.linalg.norm(v248)

bearing248 = np.degrees(
    np.arctan2(v248[1], v248[0])
)

theta_end248 = roots247[0]

theta_start248 = (
    2 * bearing248 - theta_end248
)

turn248 = (
    theta_end248 - theta_start248
)

R248 = d248 / (
    2 * np.sin(np.radians(turn248 / 2))
)

length248 = R248 * np.radians(turn248)

print("\nCiglica 248 - prilaz S281-S282")

print(f"Tetiva: {d248:.6f} m")
print(f"Pravac tetive: {bearing248:.6f} deg")
print(f"Pocetna tangenta: {theta_start248:.6f} deg")
print(f"Zavrsna tangenta: {theta_end248:.6f} deg")
print(f"Skretanje: {turn248:.6f} deg")
print(f"Radijus prilaza: {R248:.6f} m")
print(f"Duzina luka: {length248:.6f} m")
print(f"R >= 4.5: {R248 >= 4.5}")

# Ciglica 249 - rezerva za novu pocetnu tangentu

print("\nCiglica 249 - rezerva dostiznosti")

for angle249 in [
    126.416054,
    129.0,
    131.173730,
    133.0,
    135.0,
    137.0,
    140.0,
]:
    disk249 = disk_for_angle247(angle249)

    print(
        f"Tangenta {angle249:10.6f} deg | "
        f"disk {disk249:+10.6f} m2 | "
        f"{'IZVAN' if disk249 > 0 else 'UNUTAR/GRANICA'}"
    )

# Ciglica 250 - S283 i S283a pri tangenti 135 stepeni

theta250 = np.radians(135.0)

t250 = np.array([
    np.cos(theta250),
    np.sin(theta250)
])

n250 = np.array([
    -np.sin(theta250),
    np.cos(theta250)
])

R250 = 4.5
P250 = sat_points[1]

print("\nCiglica 250 - pocetna tangenta 135 deg")

for name250, index250 in [
    ("S283", 2),
    ("S283a", 3),
]:
    delta250 = sat_points[index250] - P250

    x250 = np.dot(delta250, t250)
    y250 = np.dot(delta250, n250)

    disk250 = (
        x250**2
        + (y250 - R250)**2
        - R250**2
    )

    print(
        f"{name250}: "
        f"x={x250:+.6f} m, "
        f"y={y250:+.6f} m, "
        f"disk={disk250:+.6f} m2"
    )

# Ciglica 251 - maksimalno skretanje do S283

delta251 = sat_points[2] - sat_points[1]

x251 = np.dot(delta251, t250)
y251 = np.dot(delta251, n250)

R251 = 4.5

if 0 <= y251 <= 2 * R251:
    max_turn251 = np.degrees(
        np.arccos(1 - y251 / R251)
    )
else:
    max_turn251 = None

print("\nCiglica 251 - skretanje do S283")

print(f"Uzduzno: {x251:.6f} m")
print(f"Bocno: {y251:.6f} m")

if max_turn251 is not None:
    print(
        f"Najvece dozvoljeno skretanje: "
        f"{max_turn251:.6f} deg"
    )
else:
    print("Granica nije definisana za ovaj polozaj")

print(
    f"Pravac tetive S283-S283a: "
    f"{bearing239:.6f} deg"
)

# Ciglica 252 - dostiznost S283a iz S283

P252 = sat_points[2]
Q252 = sat_points[3]

v252 = Q252 - P252
R252 = 4.5

theta_max252 = 135.0 + max_turn251

angles252 = np.linspace(
    135.0,
    theta_max252,
    6
)

print("\nCiglica 252 - S283 prema S283a")

for angle252 in angles252:
    a252 = np.radians(angle252)

    t252 = np.array([
        np.cos(a252),
        np.sin(a252)
    ])

    n252 = np.array([
        -np.sin(a252),
        np.cos(a252)
    ])

    x252 = np.dot(v252, t252)
    y252 = np.dot(v252, n252)

    disk252 = (
        x252**2
        + (y252 - R252)**2
        - R252**2
    )

    print(
        f"Tangenta {angle252:.6f} deg | "
        f"x={x252:+.6f} m | "
        f"y={y252:+.6f} m | "
        f"disk={disk252:+.6f} m2"
    )

# Ciglica 253 - dokaz za ceo interval tangenti

bearing253 = np.degrees(
    np.arctan2(v252[1], v252[0])
) % 360

theta_min253 = 135.0
theta_max253 = theta_max252

def disk253(angle_deg):
    a = np.radians(angle_deg)

    n = np.array([
        -np.sin(a),
        np.cos(a)
    ])

    y = np.dot(v252, n)

    return np.dot(v252, v252) - 2 * R252 * y

D_min253 = disk253(theta_min253)
D_max253 = disk253(theta_max253)

print("\nCiglica 253 - ceo interval")

print(f"Pravac tetive: {bearing253:.6f} deg")
print(f"Interval: {theta_min253:.6f} do {theta_max253:.6f} deg")
print(f"D na pocetku: {D_min253:+.6f} m2")
print(f"D na kraju: {D_max253:+.6f} m2")

print(
    f"D raste na intervalu: "
    f"{0 < (bearing253 - theta_max253) < 180}"
)

print(
    f"Ceo interval unutar diska: "
    f"{D_max253 < 0 and 0 < (bearing253 - theta_max253) < 180}"
)

# Ciglica 254 - projekcija S283a na granicnu kruznicu

center254 = P236 + R236 * n236
target254 = sat_points[3]

v254 = target254 - center254
d254 = np.linalg.norm(v254)

projected254 = (
    center254 + R236 * v254 / d254
)

correction254 = projected254 - target254

local_x254 = np.dot(
    projected254 - P236, t236
)

local_y254 = np.dot(
    projected254 - P236, n236
)

print("\nCiglica 254 - korekcija S283a")

print(f"Rastojanje do centra: {d254:.6f} m")
print(f"Potrebna korekcija: {np.linalg.norm(correction254):.6f} m")
print(f"Korekcija X: {correction254[0]:+.6f} m")
print(f"Korekcija Y: {correction254[1]:+.6f} m")
print(f"Projektovano uzduzno: {local_x254:+.6f} m")
print(f"Projektovano bocno: {local_y254:+.6f} m")
print(f"Projektovana tacka: {projected254}")

# Ciglica 255 - smer i duzina luka do projekcije

phi255 = np.arctan2(
    local_x254 / R236,
    1.0 - local_y254 / R236
)

phi255 = phi255 % (2 * np.pi)

length255 = R236 * phi255

theta255 = (
    np.degrees(theta_end236 + phi255)
) % 360

print("\nCiglica 255 - luk do projekcije")

print(f"Ugao luka: {np.degrees(phi255):.6f} deg")
print(f"Duzina luka: {length255:.6f} m")
print(f"Zavrsna tangenta: {theta255:.6f} deg")
print(f"Levi luk do 180 deg: {phi255 <= np.pi}")
print(f"Provera X: {R236 * np.sin(phi255) - local_x254:+.9f} m")
print(f"Provera Y: {R236 * (1 - np.cos(phi255)) - local_y254:+.9f} m")

# Ciglica 256 - osetljivost na pocetnu tangentu

print("\nCiglica 256 - promena pocetne tangente")

for correction256 in [-6, -4, -2, 0, 2, 4, 6]:

    shift256 = np.radians(correction256)

    theta256 = theta236 + shift256

    x256 = A187[0] + cumulative_trapezoid(
        np.cos(theta256), s236, initial=0
    )

    y256 = A187[1] + cumulative_trapezoid(
        np.sin(theta256), s236, initial=0
    )

    P256 = np.array([x256[-1], y256[-1]])

    t256 = np.array([
        np.cos(theta256[-1]),
        np.sin(theta256[-1])
    ])

    n256 = np.array([
        -np.sin(theta256[-1]),
        np.cos(theta256[-1])
    ])

    center256 = P256 + R236 * n256

    distance256 = np.linalg.norm(
        sat_points[3] - center256
    )

    # Najbliza tacka na celoj kruznici
    error283a256 = abs(distance256 - R236)

    error283256 = np.linalg.norm(
        P256 - sat_points[2]
    )

    print(
        f"Korekcija {correction256:+3d} deg | "
        f"S283 {error283256:.6f} m | "
        f"S283a {error283a256:.6f} m"
    )

# Ciglica 257 - uticaj duzine klotoide

print("\nCiglica 257 - duzina klotoide")

for L257 in np.arange(3.0, 6.01, 0.5):

    s257 = np.linspace(0, L257, 2001)

    gradient257 = (
        k1_234 - k0_234
    ) / L257

    theta257 = (
        theta0_234
        + k0_234 * s257
        + 0.5 * gradient257 * s257**2
    )

    x257 = A187[0] + cumulative_trapezoid(
        np.cos(theta257), s257, initial=0
    )

    y257 = A187[1] + cumulative_trapezoid(
        np.sin(theta257), s257, initial=0
    )

    P257 = np.array([x257[-1], y257[-1]])

    t257 = np.array([
        np.cos(theta257[-1]),
        np.sin(theta257[-1])
    ])

    n257 = np.array([
        -np.sin(theta257[-1]),
        np.cos(theta257[-1])
    ])

    center257 = P257 + 4.5 * n257

    error283257 = np.linalg.norm(
        P257 - sat_points[2]
    )

    error283a257 = abs(
        np.linalg.norm(sat_points[3] - center257)
        - 4.5
    )

    print(
        f"L={L257:.2f} m | "
        f"S283={error283257:.6f} m | "
        f"S283a={error283a257:.6f} m | "
        f"tangenta={np.degrees(theta257[-1]) % 360:.3f} deg"
    )

    # Ciglica 258 - kompromis izmedju S283 i S283a

lengths258 = np.array([
    3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0
])

error283_258 = np.array([
    0.887249,
    0.392759,
    0.100935,
    0.591594,
    1.080286,
    1.566230,
    2.048998
])

error283a_258 = np.array([
    1.659922,
    1.870936,
    2.077924,
    2.279759,
    2.474941,
    2.661440,
    2.836481
])

E258 = error283_258**2 + error283a_258**2

best258 = np.argmin(E258)

print("\nCiglica 258 - zajednicka greska")

for L, E in zip(lengths258, E258):
    print(f"L={L:.2f} m | E={E:.6f} m2")

print(f"Najbolja duzina: {lengths258[best258]:.2f} m")
print(f"Najmanja zajednicka greska: {E258[best258]:.6f} m2")

# Ciglica 259 - klotoida + kruzni luk R4.5

L259 = 3.0
R259 = 4.5

s259 = np.linspace(0.0, L259, 3001)

gradient259 = (k1_234 - k0_234) / L259

theta259 = (
    theta0_234
    + k0_234 * s259
    + 0.5 * gradient259 * s259**2
)

x259 = A187[0] + cumulative_trapezoid(
    np.cos(theta259), s259, initial=0
)

y259 = A187[1] + cumulative_trapezoid(
    np.sin(theta259), s259, initial=0
)

clothoid259 = np.column_stack((x259, y259))

P259 = clothoid259[-1]

t259 = np.array([
    np.cos(theta259[-1]),
    np.sin(theta259[-1])
])

n259 = np.array([
    -np.sin(theta259[-1]),
    np.cos(theta259[-1])
])

angles259 = np.linspace(0.0, np.pi, 3001)

arc259 = (
    P259[None, :]
    + R259 * np.sin(angles259)[:, None] * t259
    + R259 * (1 - np.cos(angles259))[:, None] * n259
)

path259 = np.vstack((clothoid259, arc259[1:]))

print("\nCiglica 259 - kompletna putanja")

for name259, index259 in [
    ("S283", 2),
    ("S283a", 3),
]:
    distances259 = np.linalg.norm(
        path259 - sat_points[index259],
        axis=1
    )

    idx259 = np.argmin(distances259)

    section259 = (
        "klotoida"
        if idx259 < len(clothoid259)
        else "kruzni luk"
    )

    print(
        f"{name259}: "
        f"odstupanje={distances259[idx259]:.6f} m | "
        f"deo={section259}"
    )

print(f"Ukupna duzina: {L259 + R259 * np.pi:.6f} m")
print(f"Minimalni radijus: {R259:.6f} m")

# Ciglica 260 - optimizacija duzine kompletne putanje

def evaluate260(L):
    s = np.linspace(0.0, L, 1501)

    gradient = (k1_234 - k0_234) / L

    theta = (
        theta0_234
        + k0_234 * s
        + 0.5 * gradient * s**2
    )

    x = A187[0] + cumulative_trapezoid(
        np.cos(theta), s, initial=0
    )

    y = A187[1] + cumulative_trapezoid(
        np.sin(theta), s, initial=0
    )

    clothoid = np.column_stack((x, y))
    P = clothoid[-1]

    t = np.array([
        np.cos(theta[-1]),
        np.sin(theta[-1])
    ])

    n = np.array([
        -np.sin(theta[-1]),
        np.cos(theta[-1])
    ])

    angles = np.linspace(0.0, np.pi, 2001)

    arc = (
        P[None, :]
        + 4.5 * np.sin(angles)[:, None] * t
        + 4.5 * (1 - np.cos(angles))[:, None] * n
    )

    path = np.vstack((clothoid, arc[1:]))

    errors = []

    for index in [2, 3]:
        distances = np.linalg.norm(
            path - sat_points[index], axis=1
        )
        errors.append(np.min(distances))

    return errors[0], errors[1]


print("\nCiglica 260 - duzina kompletne putanje")

best260 = None

for L260 in np.arange(1.5, 4.51, 0.25):
    e283, e283a = evaluate260(L260)

    E260 = e283**2 + e283a**2

    if best260 is None or E260 < best260[1]:
        best260 = (L260, E260, e283, e283a)

    print(
        f"L={L260:.2f} m | "
        f"S283={e283:.6f} m | "
        f"S283a={e283a:.6f} m | "
        f"E={E260:.6f} m2"
    )

print("\nNajbolji kandidat:")
print(f"L={best260[0]:.2f} m")
print(f"E={best260[1]:.6f} m2")
print(f"S283={best260[2]:.6f} m")
print(f"S283a={best260[3]:.6f} m")

# Ciglica 261 - krace klotoide i gradijent zakrivljenosti

print("\nCiglica 261 - krace klotoide")

best261 = None

for L261 in np.arange(0.25, 1.501, 0.25):

    e283, e283a = evaluate260(L261)

    E261 = e283**2 + e283a**2

    gradient261 = (
        k1_234 - k0_234
    ) / L261

    if best261 is None or E261 < best261[1]:
        best261 = (
            L261, E261, e283, e283a, gradient261
        )

    print(
        f"L={L261:.2f} m | "
        f"S283={e283:.6f} m | "
        f"S283a={e283a:.6f} m | "
        f"E={E261:.6f} m2 | "
        f"dk/ds={gradient261:.6f} 1/m2"
    )

print("\nNajbolji kandidat:")
print(f"L={best261[0]:.2f} m")
print(f"E={best261[1]:.6f} m2")
print(f"S283={best261[2]:.6f} m")
print(f"S283a={best261[3]:.6f} m")
print(f"Gradijent: {best261[4]:.6f} 1/m2")
# Ciglica 262 - precizna optimizacija duzine

from scipy.optimize import minimize_scalar

def objective262(L):
    e283, e283a = evaluate260(L)
    return e283**2 + e283a**2

result262 = minimize_scalar(
    objective262,
    bounds=(0.25, 0.75),
    method="bounded",
    options={"xatol": 1e-7}
)

L262 = result262.x
e283_262, e283a_262 = evaluate260(L262)

gradient262 = (
    k1_234 - k0_234
) / L262

print("\nCiglica 262 - optimalna duzina")

print(f"Optimizacija uspesna: {result262.success}")
print(f"Optimalna duzina: {L262:.9f} m")
print(f"Odstupanje S283: {e283_262:.6f} m")
print(f"Odstupanje S283a: {e283a_262:.6f} m")
print(f"Zajednicka greska: {result262.fun:.9f} m2")
print(f"Gradijent zakrivljenosti: {gradient262:.6f} 1/m2")
# Ciglica 263 - provera S284 na optimalnoj putanji

L263 = L262
R263 = 4.5

s263 = np.linspace(0.0, L263, 3001)

gradient263 = (k1_234 - k0_234) / L263

theta263 = (
    theta0_234
    + k0_234 * s263
    + 0.5 * gradient263 * s263**2
)

x263 = A187[0] + cumulative_trapezoid(
    np.cos(theta263), s263, initial=0
)

y263 = A187[1] + cumulative_trapezoid(
    np.sin(theta263), s263, initial=0
)

clothoid263 = np.column_stack((x263, y263))

P263 = clothoid263[-1]

t263 = np.array([
    np.cos(theta263[-1]),
    np.sin(theta263[-1])
])

n263 = np.array([
    -np.sin(theta263[-1]),
    np.cos(theta263[-1])
])

angles263 = np.linspace(0.0, np.pi, 5001)

arc263 = (
    P263[None, :]
    + R263 * np.sin(angles263)[:, None] * t263
    + R263 * (1 - np.cos(angles263))[:, None] * n263
)

path263 = np.vstack((clothoid263, arc263[1:]))

dist263 = np.linalg.norm(
    path263 - sat_points[4], axis=1
)

idx263 = np.argmin(dist263)

if idx263 < len(clothoid263):
    tangent263 = theta263[idx263]
    section263 = "klotoida"
else:
    arc_index263 = idx263 - len(clothoid263) + 1
    tangent263 = theta263[-1] + angles263[arc_index263]
    section263 = "kruzni luk"

print("\nCiglica 263 - provera S284")

print(f"Odstupanje S284: {dist263[idx263]:.6f} m")
print(f"Najblizi deo: {section263}")
print(
    f"Tangenta na najblizoj tacki: "
    f"{np.degrees(tangent263) % 360:.6f} deg"
)
print(
    f"Zeljena izlazna tangenta: "
    f"{np.degrees(theta1_187) % 360:.6f} deg"
)
# Ciglica 264 - provera izlaznih smerova

print("\nCiglica 264 - izlazne tangente")

for i264 in range(2, 6):
    delta264 = sat_points[i264 + 1] - sat_points[i264]

    bearing264 = (
        np.degrees(
            np.arctan2(delta264[1], delta264[0])
        ) % 360
    )

    length264 = np.linalg.norm(delta264)

    print(
        f"Satelitski segment {i264}-{i264 + 1}: "
        f"duzina={length264:.6f} m | "
        f"smer={bearing264:.6f} deg"
    )

print(
    f"theta1_187 = "
    f"{np.degrees(theta1_187) % 360:.6f} deg"
)

print(
    f"Tangenta putanje kod S284 = "
    f"{np.degrees(tangent263) % 360:.6f} deg"
)

# Ciglica 265 - izlazna geometrija S284-S285

print("\nCiglica 265 - izlazna geometrija")

exit_vector265 = sat_points[6] - sat_points[4]

exit_angle265 = np.arctan2(
    exit_vector265[1],
    exit_vector265[0]
)

exit_bearing265 = np.degrees(exit_angle265) % 360

curve_bearing265 = np.degrees(tangent263) % 360

difference265 = (
    (curve_bearing265 - exit_bearing265 + 180)
    % 360
) - 180

closest265 = path263[idx263]

offset265 = sat_points[4] - closest265

exit_direction265 = np.array([
    np.cos(exit_angle265),
    np.sin(exit_angle265)
])

exit_normal265 = np.array([
    -np.sin(exit_angle265),
    np.cos(exit_angle265)
])

along265 = np.dot(offset265, exit_direction265)
lateral265 = np.dot(offset265, exit_normal265)

print(f"Izlazni pravac S284-S285: {exit_bearing265:.6f} deg")
print(f"Tangenta krive: {curve_bearing265:.6f} deg")
print(f"Razlika tangenti: {difference265:.6f} deg")
print(f"Uzduzno odstupanje: {along265:.6f} m")
print(f"Poprecno odstupanje: {lateral265:.6f} m")
print(f"Ukupno odstupanje: {np.linalg.norm(offset265):.6f} m")

# Ciglica 266 - tacka kruznog luka sa izlaznom tangentom

print("\nCiglica 266 - spoj sa izlaznim pravcem")

target266 = exit_angle265
start266 = theta263[-1]

# Pozitivan ugao levog skretanja
turn266 = (target266 - start266) % (2 * np.pi)

if turn266 <= np.pi:

    point266 = (
        P263
        + R263 * np.sin(turn266) * t263
        + R263 * (1 - np.cos(turn266)) * n263
    )

    offset266 = sat_points[4] - point266

    along266 = np.dot(offset266, exit_direction265)
    lateral266 = np.dot(offset266, exit_normal265)

    print(f"Ugao kruznog luka: {np.degrees(turn266):.6f} deg")
    print(f"Duzina kruznog luka: {R263 * turn266:.6f} m")
    print(f"Uzduzno odstupanje: {along266:.6f} m")
    print(f"Poprecno odstupanje: {lateral266:.6f} m")
    print(f"Udaljenost od S284: {np.linalg.norm(offset266):.6f} m")

else:
    print(
        "Zeljena tangenta nije dostizna "
        "na levom luku do 180 stepeni."
    )
# Ciglica 267 - kruzni luk + izlazni pravac

print("\nCiglica 267 - izlazni pravac")

straight267 = np.linspace(0.0, 30.0, 3001)

line267 = (
    point266[None, :]
    + straight267[:, None] * exit_direction265
)

for name267, index267 in [
    ("S284", 4),
    ("S284a", 5),
    ("S285", 6),
]:
    distances267 = np.linalg.norm(
        line267 - sat_points[index267],
        axis=1
    )

    idx267 = np.argmin(distances267)

    print(
        f"{name267}: "
        f"odstupanje={distances267[idx267]:.6f} m | "
        f"udaljenost od spoja={straight267[idx267]:.3f} m"
    )

print(
    f"Uzduzni polozaj S284: {along266:.6f} m"
)
print(
    f"Poprecni polozaj S284: {lateral266:.6f} m"
)
# Ciglica 268 - polozaji S283 i S283a na kruznom luku

print("\nCiglica 268 - polozaji na kruznom luku")

angles268 = np.linspace(0.0, turn266, 10001)

arc268 = (
    P263[None, :]
    + R263 * np.sin(angles268)[:, None] * t263
    + R263 * (1 - np.cos(angles268))[:, None] * n263
)

for name268, index268 in [
    ("S283", 2),
    ("S283a", 3),
]:

    distances268 = np.linalg.norm(
        arc268 - sat_points[index268],
        axis=1
    )

    idx268 = np.argmin(distances268)

    angle268 = angles268[idx268]

    tangent268 = (
        np.degrees(theta263[-1] + angle268) % 360
    )

    print(
        f"{name268}: "
        f"odstupanje={distances268[idx268]:.6f} m | "
        f"ugao={np.degrees(angle268):.6f} deg | "
        f"tangenta={tangent268:.6f} deg | "
        f"put_od_spoja_klotoide={R263 * angle268:.6f} m"
    )
    # Ciglica 269 - prostor za izlaznu klotoidu

print("\nCiglica 269 - izlazna klotoida")

angle283a269 = np.radians(113.332704)

for L269 in np.arange(1.0, 5.01, 0.5):

    clothoid_turn269 = L269 / (2 * R263)

    circular_turn269 = turn266 - clothoid_turn269

    remaining269 = (
        circular_turn269 - angle283a269
    ) * R263

    print(
        f"L={L269:.2f} m | "
        f"kruzni_luk={np.degrees(circular_turn269):.3f} deg | "
        f"razmak_od_S283a={remaining269:.6f} m | "
        f"ugao_klotoide={np.degrees(clothoid_turn269):.3f} deg"
    )
    # Ciglica 270 - konstrukcija izlazne klotoide

print("\nCiglica 270 - izlazna klotoida")

L270 = 3.0
R270 = 4.5

turn_clothoid270 = L270 / (2 * R270)
turn_circle270 = turn266 - turn_clothoid270

# Kraj kruznog luka i pocetak izlazne klotoide
P270 = (
    P263
    + R270 * np.sin(turn_circle270) * t263
    + R270 * (1 - np.cos(turn_circle270)) * n263
)

theta_start270 = theta263[-1] + turn_circle270

# Zakrivljenost linearno opada od 1/R do nule
s270 = np.linspace(0.0, L270, 3001)

theta270 = (
    theta_start270
    + s270 / R270
    - s270**2 / (2 * R270 * L270)
)

x270 = P270[0] + cumulative_trapezoid(
    np.cos(theta270), s270, initial=0
)

y270 = P270[1] + cumulative_trapezoid(
    np.sin(theta270), s270, initial=0
)

end270 = np.array([x270[-1], y270[-1]])

# Polozaj zavrsetka u odnosu na S284
offset270 = sat_points[4] - end270

along270 = np.dot(offset270, exit_direction265)
lateral270 = np.dot(offset270, exit_normal265)

print(f"Duzina klotoide: {L270:.6f} m")
print(f"Pocetni ugao: {np.degrees(theta_start270) % 360:.6f} deg")
print(f"Zavrsni ugao: {np.degrees(theta270[-1]) % 360:.6f} deg")
print(f"Ciljni ugao: {exit_bearing265:.6f} deg")
print(f"Uzduzno odstupanje S284: {along270:.6f} m")
print(f"Poprecno odstupanje S284: {lateral270:.6f} m")
print(f"Udaljenost od S284: {np.linalg.norm(offset270):.6f} m")
# Ciglica 271 - izbor duzine izlazne klotoide

print("\nCiglica 271 - duzina izlazne klotoide")

best271 = None

for L271 in np.arange(1.0, 5.01, 0.25):

    R271 = 4.5

    turn_exit271 = L271 / (2 * R271)
    turn_circle271 = turn266 - turn_exit271

    P271 = (
        P263
        + R271 * np.sin(turn_circle271) * t263
        + R271 * (1 - np.cos(turn_circle271)) * n263
    )

    theta_start271 = theta263[-1] + turn_circle271

    s271 = np.linspace(0.0, L271, 2001)

    theta271 = (
        theta_start271
        + s271 / R271
        - s271**2 / (2 * R271 * L271)
    )

    x271 = P271[0] + cumulative_trapezoid(
        np.cos(theta271), s271, initial=0
    )

    y271 = P271[1] + cumulative_trapezoid(
        np.sin(theta271), s271, initial=0
    )

    end271 = np.array([x271[-1], y271[-1]])

    offset271 = sat_points[4] - end271

    along271 = np.dot(offset271, exit_direction265)
    lateral271 = np.dot(offset271, exit_normal265)

    if best271 is None or abs(lateral271) < best271[1]:
        best271 = (
            L271,
            abs(lateral271),
            along271,
            lateral271
        )

    print(
        f"L={L271:.2f} m | "
        f"uzduzno={along271:.6f} m | "
        f"poprecno={lateral271:.6f} m"
    )

print("\nNajmanje poprecno odstupanje:")
print(f"L={best271[0]:.2f} m")
print(f"Poprecno={best271[3]:.6f} m")
print(f"Uzduzno={best271[2]:.6f} m")

# Ciglica 272 - kompromis izlazne geometrije

print("\nCiglica 272 - geometrija i glatkoca")

for L272 in np.arange(1.0, 3.01, 0.5):

    turn_circle272 = turn266 - L272 / (2 * R263)

    P272 = (
        P263
        + R263 * np.sin(turn_circle272) * t263
        + R263 * (1 - np.cos(turn_circle272)) * n263
    )

    theta_start272 = theta263[-1] + turn_circle272

    s272 = np.linspace(0.0, L272, 2001)

    theta272 = (
        theta_start272
        + s272 / R263
        - s272**2 / (2 * R263 * L272)
    )

    x272 = P272[0] + cumulative_trapezoid(
        np.cos(theta272), s272, initial=0
    )

    y272 = P272[1] + cumulative_trapezoid(
        np.sin(theta272), s272, initial=0
    )

    end272 = np.array([x272[-1], y272[-1]])
    offset272 = sat_points[4] - end272

    along272 = np.dot(offset272, exit_direction265)
    lateral272 = np.dot(offset272, exit_normal265)

    gradient272 = 1.0 / (R263 * L272)

    print(
        f"L={L272:.2f} m | "
        f"poprecno={lateral272:.6f} m | "
        f"uzduzno={along272:.6f} m | "
        f"|dk/ds|={gradient272:.6f} 1/m2 | "
        f"pre_S284={along272 >= 0}"
    )
    # Ciglica 273 - provera kompletne putanje S282-S285

print("\nCiglica 273 - kompletna putanja")

L273 = 2.0
R273 = 4.5

turn_circle273 = turn266 - L273 / (2 * R273)

angles273 = np.linspace(0.0, turn_circle273, 4001)

circle273 = (
    P263[None, :]
    + R273 * np.sin(angles273)[:, None] * t263
    + R273 * (1 - np.cos(angles273))[:, None] * n263
)

P_start273 = circle273[-1]
theta_start273 = theta263[-1] + turn_circle273

s273 = np.linspace(0.0, L273, 2001)

theta273 = (
    theta_start273
    + s273 / R273
    - s273**2 / (2 * R273 * L273)
)

x273 = P_start273[0] + cumulative_trapezoid(
    np.cos(theta273), s273, initial=0
)

y273 = P_start273[1] + cumulative_trapezoid(
    np.sin(theta273), s273, initial=0
)

exit_clothoid273 = np.column_stack((x273, y273))

end273 = exit_clothoid273[-1]

straight_s273 = np.linspace(0.0, 35.0, 3501)

straight273 = (
    end273[None, :]
    + straight_s273[:, None] * exit_direction265
)

path273 = np.vstack((
    clothoid263,
    circle273[1:],
    exit_clothoid273[1:],
    straight273[1:]
))

for name273, index273 in [
    ("S282", 1),
    ("S283", 2),
    ("S283a", 3),
    ("S284", 4),
    ("S284a", 5),
    ("S285", 6),
]:
    distances273 = np.linalg.norm(
        path273 - sat_points[index273],
        axis=1
    )

    print(
        f"{name273}: "
        f"odstupanje={np.min(distances273):.6f} m"
    )

print(
    f"Zavrsna tangenta: "
    f"{np.degrees(theta273[-1]) % 360:.6f} deg"
)

print(
    f"Ciljna tangenta: "
    f"{exit_bearing265:.6f} deg"
)
# Ciglica 274 - ukupna greska rekonstrukcije

print("\nCiglica 274 - kvalitet rekonstrukcije")

errors274 = []

names274 = [
    "S282", "S283", "S283a",
    "S284", "S284a", "S285"
]

for index274, name274 in enumerate(names274, start=1):

    distances274 = np.linalg.norm(
        path273 - sat_points[index274],
        axis=1
    )

    error274 = np.min(distances274)
    errors274.append(error274)

errors274 = np.array(errors274)

rmse274 = np.sqrt(np.mean(errors274**2))
max274 = np.max(errors274)
total274 = np.sum(errors274**2)

worst274 = names274[np.argmax(errors274)]

print(f"RMSE: {rmse274:.6f} m")
print(f"Najvece odstupanje: {max274:.6f} m")
print(f"Najkriticnija tacka: {worst274}")
print(f"Zbir kvadrata gresaka: {total274:.6f} m2")
print(f"Prosecno odstupanje: {np.mean(errors274):.6f} m")

# Ciglica 275 - redosled tacaka duz putanje

print("\nCiglica 275 - redosled tacaka")

segments275 = np.diff(path273, axis=0)

lengths275 = np.linalg.norm(
    segments275, axis=1
)

distance_along275 = np.concatenate((
    [0.0],
    np.cumsum(lengths275)
))

positions275 = []

for name275, index275 in [
    ("S282", 1),
    ("S283", 2),
    ("S283a", 3),
    ("S284", 4),
    ("S284a", 5),
    ("S285", 6),
]:

    distances275 = np.linalg.norm(
        path273 - sat_points[index275],
        axis=1
    )

    idx275 = np.argmin(distances275)

    s275 = distance_along275[idx275]

    positions275.append(s275)

    print(
        f"{name275}: "
        f"s={s275:.6f} m | "
        f"odstupanje={distances275[idx275]:.6f} m"
    )

ordered275 = np.all(np.diff(positions275) > 0)

print(f"Pravilan redosled: {ordered275}")
print(f"Ukupna duzina modela: {distance_along275[-1]:.6f} m")
# Ciglica 276 - uticaj ulazne klotoide na celu putanju

print("\nCiglica 276 - ulazna klotoida")

def evaluate276(L):
    s = np.linspace(0.0, L, 1501)
    gradient = (k1_234 - k0_234) / L

    theta = (
        theta0_234
        + k0_234 * s
        + 0.5 * gradient * s**2
    )

    x = A187[0] + cumulative_trapezoid(
        np.cos(theta), s, initial=0
    )
    y = A187[1] + cumulative_trapezoid(
        np.sin(theta), s, initial=0
    )

    entry = np.column_stack((x, y))
    P = entry[-1]

    t = np.array([np.cos(theta[-1]), np.sin(theta[-1])])
    n = np.array([-np.sin(theta[-1]), np.cos(theta[-1])])

    turn_total = (exit_angle265 - theta[-1]) % (2 * np.pi)
    turn_circle = turn_total - 2.0 / (2 * 4.5)

    if not (0.0 < turn_circle <= np.pi):
        return None

    angles = np.linspace(0.0, turn_circle, 3001)

    circle = (
        P[None, :]
        + 4.5 * np.sin(angles)[:, None] * t
        + 4.5 * (1 - np.cos(angles))[:, None] * n
    )

    start = circle[-1]
    theta_start = theta[-1] + turn_circle

    se = np.linspace(0.0, 2.0, 1501)

    theta_exit = (
        theta_start
        + se / 4.5
        - se**2 / (2 * 4.5 * 2.0)
    )

    xe = start[0] + cumulative_trapezoid(
        np.cos(theta_exit), se, initial=0
    )
    ye = start[1] + cumulative_trapezoid(
        np.sin(theta_exit), se, initial=0
    )

    exit_curve = np.column_stack((xe, ye))

    straight_s = np.linspace(0.0, 35.0, 3501)
    straight = (
        exit_curve[-1][None, :]
        + straight_s[:, None] * exit_direction265
    )

    path = np.vstack((
        entry,
        circle[1:],
        exit_curve[1:],
        straight[1:]
    ))

    errors = np.array([
        np.min(np.linalg.norm(path - sat_points[i], axis=1))
        for i in range(1, 7)
    ])

    return np.sum(errors**2), errors


best276 = None

for L276 in np.arange(0.25, 2.01, 0.25):
    result276 = evaluate276(L276)

    if result276 is None:
        print(f"L={L276:.2f} m | nevalidan kruzni luk")
        continue

    E276, errors276 = result276

    if best276 is None or E276 < best276[1]:
        best276 = (L276, E276, errors276)

    print(
        f"L={L276:.2f} m | "
        f"E={E276:.6f} m2 | "
        f"S283={errors276[1]:.6f} m | "
        f"S283a={errors276[2]:.6f} m | "
        f"S284={errors276[3]:.6f} m"
    )

if best276 is not None:
    print("\nNajbolji kandidat:")
    print(f"L={best276[0]:.2f} m")
    print(f"E={best276[1]:.6f} m2")
    print(f"RMSE={np.sqrt(best276[1]/6):.6f} m")

# Ciglica 277 - osetljivost na pocetnu tangentu

print("\nCiglica 277 - pocetna tangenta")

original_theta277 = theta0_234

try:
    for correction277 in np.arange(-3.0, 3.01, 0.5):

        theta0_234 = (
            original_theta277
            + np.radians(correction277)
        )

        result277 = evaluate276(0.50)

        if result277 is None:
            print(
                f"korekcija={correction277:+.2f} deg | "
                f"nevalidna putanja"
            )
            continue

        E277, errors277 = result277

        print(
            f"korekcija={correction277:+.2f} deg | "
            f"E={E277:.6f} m2 | "
            f"S283={errors277[1]:.6f} m | "
            f"S283a={errors277[2]:.6f} m | "
            f"S284={errors277[3]:.6f} m"
        )

finally:
    theta0_234 = original_theta277
# Ciglica 278 - osetljivost na radijus

print("\nCiglica 278 - promena radijusa")

def evaluate278(R):
    L_in = 0.5
    L_out = 2.0

    k0 = k0_234
    k1 = 1.0 / R

    # Ulazna klotoida
    s = np.linspace(0.0, L_in, 1501)

    theta = (
        theta0_234
        + k0 * s
        + 0.5 * (k1 - k0) / L_in * s**2
    )

    x = A187[0] + cumulative_trapezoid(
        np.cos(theta), s, initial=0
    )
    y = A187[1] + cumulative_trapezoid(
        np.sin(theta), s, initial=0
    )

    entry = np.column_stack((x, y))
    P = entry[-1]

    t = np.array([np.cos(theta[-1]), np.sin(theta[-1])])
    n = np.array([-np.sin(theta[-1]), np.cos(theta[-1])])

    # Kružni luk
    turn_total = (exit_angle265 - theta[-1]) % (2 * np.pi)
    turn_circle = turn_total - L_out / (2 * R)

    if not (0 < turn_circle <= np.pi):
        return None

    a = np.linspace(0.0, turn_circle, 3001)

    circle = (
        P[None, :]
        + R * np.sin(a)[:, None] * t
        + R * (1 - np.cos(a))[:, None] * n
    )

    # Izlazna klotoida
    start = circle[-1]
    theta_start = theta[-1] + turn_circle

    se = np.linspace(0.0, L_out, 1501)

    theta_exit = (
        theta_start
        + se / R
        - se**2 / (2 * R * L_out)
    )

    xe = start[0] + cumulative_trapezoid(
        np.cos(theta_exit), se, initial=0
    )
    ye = start[1] + cumulative_trapezoid(
        np.sin(theta_exit), se, initial=0
    )

    exit_curve = np.column_stack((xe, ye))

    straight_s = np.linspace(0.0, 35.0, 3501)

    straight = (
        exit_curve[-1][None, :]
        + straight_s[:, None] * exit_direction265
    )

    path = np.vstack((
        entry,
        circle[1:],
        exit_curve[1:],
        straight[1:]
    ))

    errors = np.array([
        np.min(np.linalg.norm(path - sat_points[i], axis=1))
        for i in range(1, 7)
    ])

    return np.sum(errors**2), errors


best278 = None

for R278 in np.arange(4.5, 6.01, 0.25):
    result278 = evaluate278(R278)

    if result278 is None:
        print(f"R={R278:.2f} m | nevalidan luk")
        continue

    E278, errors278 = result278

    if best278 is None or E278 < best278[1]:
        best278 = (R278, E278)

    print(
        f"R={R278:.2f} m | "
        f"E={E278:.6f} m2 | "
        f"S283={errors278[1]:.6f} m | "
        f"S283a={errors278[2]:.6f} m | "
        f"S284={errors278[3]:.6f} m"
    )

print("\nNajbolji kandidat:")
print(f"R={best278[0]:.2f} m")
print(f"E={best278[1]:.6f} m2")

# Ciglica 279 - cuvanje rekonstruisane serpentine
'''
from pathlib import Path

file279 = Path(__file__).resolve().parent / "stelvio_hairpin_282_285.npz"

np.savez(
    file279,
    path=path273,
    satellite_points=sat_points,
    entry_length=L262,
    exit_length=L273,
    radius=4.5,
    entry_angle_deg=np.degrees(theta0_234),
    exit_angle_deg=np.degrees(exit_angle265),
)

with np.load(file279) as saved279:
    same279 = np.array_equal(saved279["path"], path273)
    print("\nCiglica 279 - provera cuvanja")
    print("Datoteka:", file279)
    print("Broj tacaka:", len(saved279["path"]))
    print("Identicna putanja:", same279)
    '''
def load_s282_s285_path():
    from pathlib import Path
    import numpy as np

    filename = (
        Path(__file__).parent
        / "stelvio_hairpin_282_285.npz"
    )

    with np.load(filename) as data:
        points = data["path"].copy()

    return points