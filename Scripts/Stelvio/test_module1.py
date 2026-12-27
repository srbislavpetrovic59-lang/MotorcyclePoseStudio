from curve_builder import (
    bezier_control_points,
    auto_exit_handle,
    minimum_bezier_radius,
)

start = (-8909.79348080414, -9489.717730867722)
end = (-8892.121748501859, -9480.345759192965)

print("Ciglica 322 - obe kontrolne rucice")
print("Ulaz [m]   Izlaz [m]   Rmin [m]")

for entry_handle in (6.0, 8.0, 10.0, 12.0, 14.0):
    try:
        exit_handle = auto_exit_handle(
            start=start,
            end=end,
            entry_angle=28.947250,
            exit_angle=36.992624,
            entry_handle=entry_handle,
            target_radius=4.5,
        )

        points = bezier_control_points(
            start, end,
            28.947250, 36.992624,
            entry_handle, exit_handle,
        )

        radius = minimum_bezier_radius(*points)

        print(
            f"{entry_handle:8.3f}   "
            f"{exit_handle:9.6f}   "
            f"{radius['minimum_radius']:8.6f}"
        )

    except ValueError as error:
        print(f"{entry_handle:8.3f}   Nema resenja: {error}")


import numpy as np
import math
from pathlib import Path
from scipy.interpolate import BSpline

from stelvio_transitions import (
    load_stelvio_points,
    P411_BEZIER_POINTS,
)
from curve_builder import tangent_angle

gpx = (
    Path(r"C:\Vezbe\MotorcyclePoseSim\stelvio_terrain\data")
    / "salita-al-passo-dello-stelvio-da-prato.gpx"
)

points = np.asarray(load_stelvio_points(gpx))

p0, p1, p2, p3 = [
    np.asarray(p, dtype=float)
    for p in P411_BEZIER_POINTS
]

start = p3

a, b = points[414], points[415]
direction = (b-a) / np.linalg.norm(b-a)
end = a + 10.0 * direction

entry = math.radians(tangent_angle(p2, p3))
exit_angle = math.radians(tangent_angle(a, b))

entry_dir = np.array([
    math.cos(entry), math.sin(entry)
])
exit_dir = np.array([
    math.cos(exit_angle), math.sin(exit_angle)
])

normal = np.array([
    -entry_dir[1], entry_dir[0]
])

knots = np.array([
    0, 0, 0, 0,
    1/3, 2/3,
    1, 1, 1, 1
], dtype=float)

control = np.vstack([
    start,
    start + 3.0 * entry_dir,
    points[412] + [-0.358884, -0.421822],
    points[413] + [-1.896513, 3.680173],
    end - 3.0 * exit_dir,
    end
])

def curvature(spline):
    v = spline.derivative(1)(0.0)
    acc = spline.derivative(2)(0.0)
    return np.linalg.det(np.stack([v, acc])) / np.linalg.norm(v)**3

spline = BSpline(knots, control, 3)
k_old = curvature(spline)

bez_d1 = 3.0 * (p3-p2)
bez_d2 = 6.0 * (p3-2*p2+p1)

k_target = np.linalg.det(
    np.stack([bez_d1, bez_d2])
) / np.linalg.norm(bez_d1)**3

# Pocetna brzina B-spline krive
v = spline.derivative(1)(0.0)
speed = np.linalg.norm(v)

# Za ovaj cvorni vektor:
# promena drugog izvoda = 54 * promena C2
factor = 27.0

delta_normal = (
    (k_target-k_old) * speed**2 / factor
)

new_control = control.copy()
new_control[2] += delta_normal * normal

new_spline = BSpline(knots, new_control, 3)
print("Ciglica 379 - uticaj C3 uz fiksiran G2")
print("C3 dx | C3 dy | Minimalni R | G2 greska")

'''for dx in [-1.0]:
    for dy in [-1.0]:
        trial_control = new_control.copy()
        trial_control[3] += np.array([dx, dy])

        trial = BSpline(knots, trial_control, 3)

        u = np.linspace(0.0, 1.0, 10001)

        d1 = trial.derivative(1)(u)
        d2 = trial.derivative(2)(u)

        speed = np.linalg.norm(d1, axis=1)

        cross = (
            d1[:, 0] * d2[:, 1]
            - d1[:, 1] * d2[:, 0]
        )

        k = cross / speed**3
        radius = 1.0 / np.max(np.abs(k))
        i = np.argmax(np.abs(k))

        print(f"Kriticni u: {u[i]:.6f}")
        print(f"Zakrivljenost: {k[i]:+.9f} 1/m")
        print(f"Pozicija: {trial(u[i])}")
        print(f"Radijus na pocetku: {1.0 / abs(k[0]):.6f} m")
        print(f"Radijus na kraju: {1.0 / abs(k[-1]):.6f} m")

        g2_error = curvature(trial) - k_target

        print(
            f"{dx:+5.1f}   "
            f"{dy:+5.1f}   "
            f"{radius:10.6f}   "
            f"{g2_error:+.9f}"
        )
        '''
print("Ciglica 382 - tangencijalno pomeranje C2")
print("C2 pomeraj | Minimalni R | Kriticni u | G2 greska")
for shift in np.arange(0.10, 0.201, 0.01):

    trial_control = new_control.copy()

    # Zadrzavamo najbolji dosadasnji pomeraj C3
    trial_control[3] += np.array([-1.0, -1.0])

    # C2 pomeramo samo duz pocetne tangente
    trial_control[2] += shift * entry_dir

    trial = BSpline(knots, trial_control, 3)

    u = np.linspace(0.0, 1.0, 10001)
    d1 = trial.derivative(1)(u)
    d2 = trial.derivative(2)(u)

    speed = np.linalg.norm(d1, axis=1)
    cross = d1[:, 0] * d2[:, 1] - d1[:, 1] * d2[:, 0]
    k = cross / speed**3

    i = np.argmax(np.abs(k))
    radius = 1.0 / abs(k[i])
    g2_error = curvature(trial) - k_target

    print(
        f"{shift:+8.2f} m | "
        f"{radius:10.6f} m | "
        f"{u[i]:.6f} | "
        f"{g2_error:+.9f}"
    )
u = np.linspace(0.0, 1.0, 20001)

d1 = new_spline.derivative(1)(u)
d2 = new_spline.derivative(2)(u)

speed = np.linalg.norm(d1, axis=1)

cross = (
    d1[:, 0] * d2[:, 1]
    - d1[:, 1] * d2[:, 0]
)

curvature_values = cross / speed**3

i = np.argmax(np.abs(curvature_values))

min_radius = 1.0 / abs(curvature_values[i])

print("Ciglica 378 - radijus posle G2 korekcije")
print(f"Minimalni radijus: {min_radius:.9f} m")
print(f"Kriticni parametar: {u[i]:.9f}")
print(f"Minimalna brzina: {speed.min():.6f}")
print(f"R >= 4.5 m: {min_radius >= 4.5}")
k_new = curvature(new_spline)

print("Ciglica 375 - korekcija C2 za G2")
print(f"Stara zakrivljenost: {k_old:+.9f} 1/m")
print(f"Ciljna zakrivljenost: {k_target:+.9f} 1/m")
print(f"Pomeraj C2 po normali: {delta_normal:+.9f} m")
print(f"Nova zakrivljenost: {k_new:+.9f} 1/m")
print(f"G2 greska: {k_new-k_target:+.12f} 1/m")
print(f"G2 zadovoljen: {abs(k_new-k_target)<1e-8}")



import numpy as np
import math
from pathlib import Path
from scipy.interpolate import BSpline
from scipy.optimize import minimize
from stelvio_transitions import load_stelvio_points, P411_BEZIER_POINTS
from curve_builder import tangent_angle

gpx = Path(r"C:\Vezbe\MotorcyclePoseSim\stelvio_terrain\data") / "salita-al-passo-dello-stelvio-da-prato.gpx"
points = np.asarray(load_stelvio_points(gpx), dtype=float)

p0, p1, p2, p3 = [
    np.asarray(p, dtype=float) for p in P411_BEZIER_POINTS
]

a, b = points[414], points[415]
direction = (b-a) / np.linalg.norm(b-a)
end = a + 10.0 * direction

entry_angle = math.radians(tangent_angle(p2, p3))
exit_angle = math.radians(tangent_angle(a, b))

entry_dir = np.array([math.cos(entry_angle), math.sin(entry_angle)])
exit_dir = np.array([math.cos(exit_angle), math.sin(exit_angle)])
normal = np.array([-entry_dir[1], entry_dir[0]])

knots = np.array([0,0,0,0,1/3,2/3,1,1,1,1], dtype=float)

control = np.vstack([
    p3,
    p3 + 3.0*entry_dir,
    points[412] + [-0.358884, -0.421822],
    points[413] + [-1.896513, 3.680173],
    end - 3.0*exit_dir,
    end
])

def signed_curvature(spline, u):
    d1 = spline.derivative(1)(u)
    d2 = spline.derivative(2)(u)
    cross = d1[...,0]*d2[...,1] - d1[...,1]*d2[...,0]
    speed = np.linalg.norm(d1, axis=-1)
    return cross / speed**3

original = BSpline(knots, control, 3)

bez_d1 = 3*(p3-p2)
bez_d2 = 6*(p3-2*p2+p1)
target = np.linalg.det(np.stack([bez_d1,bez_d2])) / np.linalg.norm(bez_d1)**3

speed0 = np.linalg.norm(original.derivative(1)(0.0))
delta = (target - signed_curvature(original, 0.0))*speed0**2/27.0

control[2] += delta*normal

base = control.copy()

# Promenljive: pomeraj C2 po tangenti, pomeraji C3 po X i Y
def make_spline(x):
    c = base.copy()
    c[2] += x[0]*entry_dir
    c[3] += np.array([x[1], x[2]])
    return BSpline(knots, c, 3)

u = np.linspace(0.0, 1.0, 2001)
limit = 1.0/4.5

def max_curvature(x):
    return np.max(np.abs(signed_curvature(make_spline(x), u)))

def objective(x):
    # Maksimizujemo najmanji radijus.
    # Blaga kazna za velike pomeraje.
    return max_curvature(x) + 0.00001*np.dot(x,x)
def initial_curvature_slope(x):
    s = make_spline(x)
    h = 1e-5

    k0 = float(signed_curvature(s, 0.0))
    k1 = float(signed_curvature(s, h))
    k2 = float(signed_curvature(s, 2*h))

    # Jednostrana razlika drugog reda
    return (-3*k0 + 4*k1 - k2) / (2*h)
result = minimize(
    objective,
    x0=np.array([0.19, -1.0, -1.0]),
    method="SLSQP",
    bounds=[(-2, 2), (-5, 5), (-5, 5)],
    constraints=[
    {
        "type": "ineq",
        "fun": lambda x: -initial_curvature_slope(x)
    },
    {
        "type": "ineq",
        "fun": lambda x: 1.0 / 4.5 - max_curvature(x)
    }
],
    options={"maxiter": 300, "ftol": 1e-11}
)
print("Ciglica 392a - stanje optimizacije")
print("Optimizator uspeo:", result.success)
print("Poruka:", result.message)
print("Pomeraji C2/C3:", result.x)
spline = make_spline(result.x)
from scipy.spatial import cKDTree

# Uzorkujemo rekonstruisanu krivu
curve_points = spline(np.linspace(0.0, 1.0, 10001))

# GPX polilinija P409-P415
gpx_points = points[409:416]

# Gusto uzorkujemo svaki GPX segment
polyline = []

for a, b in zip(gpx_points[:-1], gpx_points[1:]):
    t = np.linspace(0.0, 1.0, 1001)
    polyline.append(a[None, :] + t[:, None] * (b-a))

polyline = np.vstack(polyline)

# Rastojanje svake tacke krive do GPX polilinije
tree = cKDTree(polyline)
distances, _ = tree.query(curve_points)

print("Ciglica 395 - odstupanje od GPX")
print(f"Maksimalno odstupanje: {distances.max():.6f} m")
print(f"Srednje odstupanje: {distances.mean():.6f} m")
print(f"RMSE: {np.sqrt(np.mean(distances**2)):.6f} m")
print(f"Odstupanje <= 3 m: {distances.max() <= 3.0}")
from scipy.optimize import minimize_scalar
from pathlib import Path

output = Path("stelvio_hairpin_411_415.npz")

# Rekonstruišemo konačne kontrolne tačke
final_control = base.copy()
final_control[2] += result.x[0] * entry_dir
final_control[3] += result.x[1:3]

np.savez(
    output,
    control=final_control,
    knots=knots,
    degree=np.array(3),
    optimization=result.x,
    min_radius=np.array(
        1.0 / np.max(
            np.abs(signed_curvature(spline, np.linspace(0.0, 1.0, 20001)))
        )
    ),
    max_gpx_deviation=np.array(distances.max()),
    g2_error=np.array(
        float(signed_curvature(spline, 0.0)) - target
    )
)

# Provera da li se sačuvana kriva identično rekonstruiše
saved = np.load(output)

restored = BSpline(
    saved["knots"],
    saved["control"],
    int(saved["degree"])
)

u_test = np.linspace(0.0, 1.0, 1001)

max_error = np.max(
    np.linalg.norm(
        restored(u_test) - spline(u_test),
        axis=1
    )
)

print("Ciglica 396 - cuvanje geometrije")
print("Datoteka:", output.resolve())
print(f"Greska rekonstrukcije: {max_error:.12f} m")
print("Identicna kriva:", max_error < 1e-9)
def abs_k(t):
    return abs(float(signed_curvature(spline, t)))

candidates = []

for lo, hi in [(0.0, 1/3), (1/3, 2/3), (2/3, 1.0)]:
    grid = np.linspace(lo, hi, 101)

    for t in grid:
        candidates.append((abs_k(t), t))

    for left, right in zip(grid[:-1], grid[1:]):
        res = minimize_scalar(
            lambda t: -abs_k(t),
            bounds=(left, right),
            method="bounded",
            options={"xatol": 1e-13}
        )
        candidates.append((abs_k(res.x), res.x))

kmax, ucritical = max(candidates)
rmin = 1.0 / kmax

print("Ciglica 394 - precizna provera")
print(f"Minimalni radijus: {rmin:.12f} m")
print(f"Kriticni u: {ucritical:.12f}")
print(f"G2 greska: {float(signed_curvature(spline, 0.0))-target:+.12f}")
print(f"Pocetni izvod: {initial_curvature_slope(result.x):+.12f}")
print(f"R >= 4.5 m: {rmin >= 4.5}")
from scipy.optimize import minimize_scalar

intervals = [(0.0, 1/3), (1/3, 2/3), (2/3, 1.0)]

candidates = []

def abs_k(t):
    return abs(float(signed_curvature(spline, t)))

for lo, hi in intervals:
    grid = np.linspace(lo, hi, 101)

    for t in grid:
        candidates.append((abs_k(t), t))

    for left, right in zip(grid[:-1], grid[1:]):
        res = minimize_scalar(
            lambda t: -abs_k(t),
            bounds=(left, right),
            method="bounded",
            options={"xatol": 1e-13}
        )
        candidates.append((abs_k(res.x), res.x))

kmax, ucritical = max(candidates)
rmin = 1.0 / kmax

print("Ciglica 391 - precizna provera")
print("Optimizator uspeo:", result.success)
print("Pomeraji C2/C3:", result.x)
print(f"Minimalni radijus: {rmin:.12f} m")
print(f"Kriticni u: {ucritical:.12f}")
print(f"G2 greska: {float(signed_curvature(spline, 0.0))-target:+.12f}")
print(f"R >= 4.5 m: {rmin >= 4.5}")
print("Ciglica 389 - pocetni izvod zakrivljenosti")

for h in [1e-3, 1e-4, 1e-5, 1e-6]:
    k0 = float(signed_curvature(spline, 0.0))
    kh = float(signed_curvature(spline, h))

    dk_du = (kh - k0) / h

    print(
        f"h={h:.0e}  "
        f"dk/du={dk_du:+.12f}"
    )
print("Ciglica 388 - zakrivljenost neposredno iza G2 spoja")
print("u          R [m]           k [1/m]")

for t in [
    0.0,
    0.0001,
    0.0002,
    0.00025,
    0.0003,
    0.0005,
    0.001,
    0.002,
    0.005,
    0.01
]:
    k = float(signed_curvature(spline, t))
    radius = 1.0 / abs(k)

    print(f"{t:8.5f}   {radius:14.9f}   {k:+.12f}")
k = signed_curvature(spline, u)
idx = np.argmax(np.abs(k))
rmin = 1.0/abs(k[idx])
g2_error = signed_curvature(spline, 0.0)-target
from scipy.optimize import minimize_scalar

def abs_curvature(t):
    return abs(float(signed_curvature(spline, t)))

# Proveravamo svaki interval izmedju cvorova B-splajna.
intervals = [(0.0, 1/3), (1/3, 2/3), (2/3, 1.0)]

candidates = [(abs_curvature(t), t) for t in [0.0, 1/3, 2/3, 1.0]]

for lo, hi in intervals:
    # Vise pocetnih podintervala da ne previdimo lokalni maksimum.
    grid = np.linspace(lo, hi, 101)

    for left, right in zip(grid[:-1], grid[1:]):
        res = minimize_scalar(
            lambda t: -abs_curvature(t),
            bounds=(left, right),
            method="bounded",
            options={"xatol": 1e-13},
           
        )
        candidates.append((abs_curvature(res.x), res.x))

kmax, ucritical = max(candidates)

print()
print("Ciglica 387 - precizna provera")
print(f"Minimalni radijus: {1.0/kmax:.12f} m")
print(f"Kriticni parametar: {ucritical:.12f}")
print(f"Maksimalna zakrivljenost: {kmax:.12f} 1/m")
print(f"G2 greska: {signed_curvature(spline, 0.0)-target:+.12f}")
print(f"R >= 4.5 m: {kmax <= 1.0/4.5}")
print("Ciglica 386 - zajednicka optimizacija")
print("Uspeh optimizatora:", result.success)
print("Poruka:", result.message)
print("Pomeraji C2/C3:", result.x)
print(f"Minimalni radijus: {rmin:.9f} m")
print(f"Kriticni u: {u[idx]:.6f}")
print(f"G2 greska: {g2_error:+.12f}")
print("R >= 4.5 m:", rmin >= 4.5)
print("G2 zadovoljen:", abs(g2_error)<1e-8)
print("Ciglica 390 - ogranicenje pocetne zakrivljenosti")
print(f"Pocetni izvod: {initial_curvature_slope(result.x):+.12f}")
print("Uslov izvoda:", initial_curvature_slope(result.x) <= 1e-8)



import numpy as np
from scipy.interpolate import BPoly, PPoly
from scipy.integrate import cumulative_trapezoid

from stelvio_transitions import P411_BEZIER_POINTS

p0, p1, p2, p3 = [
    np.asarray(p, dtype=float)
    for p in P411_BEZIER_POINTS
]

original = BPoly.from_derivatives(
    [0.0, 1.0],
    [
        [p0, 3*(p1-p0)],
        [p3, 3*(p3-p2)]
    ]
)

tangent = original.derivative(1)(1.0)
normal = np.array([-tangent[1], tangent[0]])
normal /= np.linalg.norm(normal)

q = PPoly(
    np.array([
        [-1.0], [3.0], [-3.0],
        [1.0], [0.0], [0.0], [0.0]
    ]),
    [0.0, 1.0]
)

A = 26.251896514
t = np.linspace(0, 1, 20001)

def geometry(t):
    d1 = (
        original.derivative(1)(t)
        + A*q.derivative(1)(t)[:, None]*normal
    )
    d2 = (
        original.derivative(2)(t)
        + A*q.derivative(2)(t)[:, None]*normal
    )
    return d1, d2

def measurements(d1, d2):
    speed = np.linalg.norm(d1, axis=1)
    cross = d1[:,0]*d2[:,1] - d1[:,1]*d2[:,0]
    curvature = cross / speed**3
    length = np.trapz(speed, t)
    radius = 1 / np.max(np.abs(curvature))
    return length, radius, curvature

d1, d2 = geometry(t)
L1, R1, k1 = measurements(d1, d2)

# Obrnuta parametrizacija: C_reverse(t) = C(1-t)
d1_reverse, d2_reverse = geometry(1-t)
d1_reverse = -d1_reverse

L2, R2, k2 = measurements(d1_reverse, d2_reverse)

print("Ciglica 469 - obrtanje geometrije")
print(f"Uzbrdo:  L={L1:.6f} m, Rmin={R1:.6f} m")
print(f"Nizbrdo: L={L2:.6f} m, Rmin={R2:.6f} m")
print(f"Razlika duzina: {abs(L1-L2):.10f} m")
print(f"Razlika radijusa: {abs(R1-R2):.10f} m")

assert np.isclose(L1, L2, atol=1e-9)
assert np.isclose(R1, R2, atol=1e-9)
assert np.allclose(k2, -k1[::-1], atol=1e-9)

print("TEST: ZELENO")

