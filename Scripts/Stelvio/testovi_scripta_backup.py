
@'
import math
import xml.etree.ElementTree as ET
from hairpin_geometry import polygon_self_intersects
from hairpin_builder import build_validated_polygon
from hairpin_geometry import segments_properly_cross
from gpx_cleaner import remove_immediate_backtracks
from gpx_projection import project_route_to_meters
from stelvio_hairpins import STELVIO_HAIRPINS
from hairpin_geometry import inner_intersection, line_intersection
from hairpin_geometry import triangles_overlap


path = r"C:\Vezbe\MotorcyclePoseSim\stelvio_terrain\data\salita-al-passo-dello-stelvio-da-prato.gpx"

root = ET.parse(path).getroot()
ns = {"g": "http://www.topografix.com/GPX/1/1"}

points = [
    (float(p.get("lon")), float(p.get("lat")))
    for p in root.findall(".//g:trkpt", ns)
]
def segment_angle(a, b):
    return math.degrees(math.atan2(
        b[1] - a[1],
        b[0] - a[0]
    ))


def angle_change(a1, a2):
    return (a2 - a1 + 180) % 360 - 180
xy = project_route_to_meters(
    remove_immediate_backtracks(points)
)
angles = []
from hairpin_geometry import distance_to_segment

a = xy[186]
b = xy[187]

c = xy[188]
d = xy[189]

distances = [
    distance_to_segment(a, c, d),
    distance_to_segment(b, c, d),
    distance_to_segment(c, a, b),
    distance_to_segment(d, a, b),
]

print(
    f"Razmak krakova P185-P186 / P189-P190: "
    f"{min(distances):.2f} m"
)

pairs = [
    ("P186-P188", xy[186], xy[188]),
    ("P187-P188", xy[187], xy[188]),
    ("P187-P189", xy[187], xy[189]),
]

for name, a, b in pairs:
    print(f"{name}: {math.dist(a, b):.2f} m")

from hairpin_geometry import projection_t

a = xy[186]
b = xy[187]

c = xy[188]
d = xy[189]

t1 = projection_t(b, c, d)
t2 = projection_t(c, a, b)

print(f"P187 na izlaznom segmentu: t={t1:.3f}")
print(f"P188 na ulaznom segmentu: t={t2:.3f}")
xy = project_route_to_meters(
    remove_immediate_backtracks(points)
)

for i, j, direction in STELVIO_HAIRPINS:
    g = {
        "points": [xy[i-1], xy[i], xy[j], xy[j+1]],
        "direction": direction,
    }

    center = inner_intersection(g)
    if i == 187 and center is not None:
        print("P187 udaljenost od centra:",
              f"{math.dist(xy[187], center):.2f} m")

        print("P188 udaljenost od centra:",
              f"{math.dist(xy[188], center):.2f} m")
        a1 = math.atan2(
        xy[187][1] - center[1],
        xy[187][0] - center[0]
        )

        a2 = math.atan2(
            xy[188][1] - center[1],
            xy[188][0] - center[0]
        )

        sweep = (math.degrees(a2 - a1) + 180) % 360 - 180

        print(f"P187-P188 ugao oko centra: {sweep:+.2f}")
        radius = (
            math.dist(xy[187], center)
            + math.dist(xy[188], center)
        ) / 2

        arc_length = radius * math.radians(abs(sweep))
        chord_length = math.dist(xy[187], xy[188])

        print(f"Prosecan poluprecnik: {radius:.3f} m")
        print(f"Duzina kruznog luka: {arc_length:.3f} m")
        print(f"GPX segment: {chord_length:.3f} m")
        tangent_start = math.degrees(a1) + 90
        tangent_end = math.degrees(a2) + 90

        entry_angle = segment_angle(xy[186], xy[187])
        exit_angle = segment_angle(xy[188], xy[189])

        print(
            "Odstupanje ulazne tangente:",
            f"{angle_change(entry_angle, tangent_start):+.2f}"
        )

        print(
            "Odstupanje izlazne tangente:",
            f"{angle_change(tangent_end, exit_angle):+.2f}"
        )
        def cross_side(a, b, p):
            return (
                (b[0] - a[0]) * (p[1] - a[1])
                - (b[1] - a[1]) * (p[0] - a[0])
            )

        print(
            "Centar prema ulaznom kraku:",
            f"{cross_side(xy[186], xy[187], center):+.3f}"
        )

        print(
            "Centar prema izlaznom kraku:",
            f"{cross_side(xy[188], xy[189], center):+.3f}"
        )
        def foot_on_line(p, a, b):
            t = projection_t(p, a, b)
            return (
                a[0] + t * (b[0] - a[0]),
                a[1] + t * (b[1] - a[1])
            )

        tangent_in = foot_on_line(
            center, xy[186], xy[187]
        )

        tangent_out = foot_on_line(
            center, xy[188], xy[189]
        )

        print(
            "Ulazna tacka tangencije, t:",
            f"{projection_t(center, xy[186], xy[187]):.3f}"
        )

        print(
            "Izlazna tacka tangencije, t:",
            f"{projection_t(center, xy[188], xy[189]):.3f}"
        )
        angle_in = math.atan2(
            tangent_in[1] - center[1],
            tangent_in[0] - center[0]
        )

        angle_out = math.atan2(
            tangent_out[1] - center[1],
            tangent_out[0] - center[0]
        )

        sweep_left = (
            math.degrees(angle_out - angle_in) % 360
        )

        print(f"Ugao tangencijalnog LEFT luka: {sweep_left:.2f}")
        tangent_angle_in = math.degrees(angle_in) + 90
        tangent_angle_out = math.degrees(angle_out) + 90

        road_angle_in = segment_angle(xy[186], xy[187])
        road_angle_out = segment_angle(xy[188], xy[189])

        print(
            "Ulaz, razlika smerova:",
            f"{angle_change(road_angle_in, tangent_angle_in):+.2f}"
        )

        print(
            "Izlaz, razlika smerova:",
            f"{angle_change(tangent_angle_out, road_angle_out):+.2f}"
        )
        from hairpin_geometry import make_outer_arc

        arc = make_outer_arc(
            center,
            tangent_in,
            tangent_out,
            side=1,
            radius=3.0
        )

        print(f"Broj tacaka luka: {len(arc)}")
        print(f"Pocetak luka - greska: {math.dist(arc[0], tangent_in):.6f} m")
        print(f"Kraj luka - greska: {math.dist(arc[-1], tangent_out):.6f} m")
        def min_distance_to_arc(point, arc):
            return min(
                distance_to_segment(point, arc[k], arc[k + 1])
                for k in range(len(arc) - 1)
            )

        print(
            "P187 do luka:",
            f"{min_distance_to_arc(xy[187], arc):.3f} m"
        )

        print(
            "P188 do luka:",
            f"{min_distance_to_arc(xy[188], arc):.3f} m"
        )
        for idx in (187, 188):
            radial_distance = math.dist(xy[idx], center)
            difference = radial_distance - 3.0

            print(
                f"P{idx}: odstupanje od kruznice = "
                f"{difference:+.3f} m"
            )
        midpoint = (
            (xy[187][0] + xy[188][0]) / 2,
            (xy[187][1] + xy[188][1]) / 2
        )

        print(
            "Centar do sredine GPX segmenta:",
            f"{math.dist(center, midpoint):.3f} m"
        )

        print(
            "Centar do GPX segmenta:",
            f"{distance_to_segment(center, xy[187], xy[188]):.3f} m"
        )
        print(
            "Sredina GPX segmenta do luka:",
            f"{min_distance_to_arc(midpoint, arc):.3f} m"
        )
        arc_midpoint = arc[len(arc) // 2]

        cross = (
            (xy[188][0] - xy[187][0])
            * (arc_midpoint[1] - xy[187][1])
            -
            (xy[188][1] - xy[187][1])
            * (arc_midpoint[0] - xy[187][0])
        )

        print(f"Polozaj sredine luka: {cross:+.3f}")
        print(
            "Centar prema P187-P188:",
            f"{cross_side(xy[187], xy[188], center):+.3f}"
        )
        road_width = 6.0
        half_width = road_width / 2

        centerline_radius = 3.0
        inner_radius = centerline_radius - half_width
        outer_radius = centerline_radius + half_width

        print(f"Unutrasnji poluprecnik: {inner_radius:.3f} m")
        print(f"Spoljasnji poluprecnik: {outer_radius:.3f} m")
        segments = [
            (186, 187),
            (187, 188),
            (188, 189),
        ]

        for a, b in segments:
            distance = distance_to_segment(
                center, xy[a], xy[b]
            )
            print(
                f"Centar do P{a}-P{b}: "
                f"{distance:.3f} m"
            )
        penetration = 3.0 - distance_to_segment(
            center,
            xy[187],
            xy[188]
        )
        print(
            f"Ulazak GPX segmenta u kruznicu: "
            f"{penetration:.3f} m"
        )
        print(
            "Razmak tacaka tangencije:",
            f"{math.dist(tangent_in, tangent_out):.3f} m"
        )
        print(
            "Ulazna tangencija do P187:",
            f"{math.dist(tangent_in, xy[187]):.3f} m"
        )

        print(
            "Izlazna tangencija do P188:",
            f"{math.dist(tangent_out, xy[188]):.3f} m"
        )
        new_radius = 6.0
        old_radius = 3.0

        angle_rad = math.radians(124.58)

        old_tangent_distance = old_radius * math.tan(angle_rad / 2)
        new_tangent_distance = new_radius * math.tan(angle_rad / 2)

        print(f"Stara tangentna duzina: {old_tangent_distance:.3f} m")
        print(f"Nova tangentna duzina: {new_tangent_distance:.3f} m")
        print(f"Potrebno pomeranje: {new_tangent_distance - old_tangent_distance:.3f} m")
        center6 = inner_intersection(g, distance=6.0)

        if center6 is not None:
            t_in6 = projection_t(
                center6, xy[186], xy[187]
            )

            t_out6 = projection_t(
                center6, xy[188], xy[189]
            )

            print(f"R=6 m, ulazna tangencija: t={t_in6:.3f}")
            print(f"R=6 m, izlazna tangencija: t={t_out6:.3f}")
        if center6 is not None:
            tangent_in6 = foot_on_line(
                center6, xy[186], xy[187]
            )

            tangent_out6 = foot_on_line(
                center6, xy[188], xy[189]
            )

            arc6 = make_outer_arc(
                center6,
                tangent_in6,
                tangent_out6,
                side=1,
                radius=6.0
            )
            print(
                "R=3, sredina GPX do luka:",
                f"{min_distance_to_arc(midpoint, arc):.3f} m"
            )

            print(
                "R=6, sredina GPX do luka:",
                f"{min_distance_to_arc(midpoint, arc6):.3f} m"
            )
            print(
                "R=6, P187 do luka:",
                f"{min_distance_to_arc(xy[187], arc6):.3f} m"
            )

            print(
                "R=6, P188 do luka:",
                f"{min_distance_to_arc(xy[188], arc6):.3f} m"
            )
        center45 = inner_intersection(g, distance=4.5)

        if center45 is not None:
            tin45 = foot_on_line(
                center45, xy[186], xy[187]
            )

            tout45 = foot_on_line(
                center45, xy[188], xy[189]
            )

            arc45 = make_outer_arc(
                center45, tin45, tout45,
                side=1, radius=4.5
            )

            for name, point in [
                ("P187", xy[187]),
                ("Sredina", midpoint),
                ("P188", xy[188])
            ]:
                print(
                    f"R=4.5, {name}: "
                    f"{min_distance_to_arc(point, arc45):.3f} m"
                )    
        road_half_width = 3.0

        for radius in (3.0, 4.5, 6.0):
            inner_radius = radius - road_half_width
            outer_radius = radius + road_half_width

            print(
                f"R={radius:.1f} m: "
                f"unutrasnja={inner_radius:.1f} m, "
                f"spoljasnja={outer_radius:.1f} m"
            )
        if center45 is not None:
            t_in45 = projection_t(
                center45, xy[186], xy[187]
            )

            t_out45 = projection_t(
                center45, xy[188], xy[189]
            )

            print(f"R=4.5, ulazna tangencija: t={t_in45:.3f}")
            print(f"R=4.5, izlazna tangencija: t={t_out45:.3f}")
        radial_errors = [
            abs(math.dist(p, center45) - 4.5)
            for p in arc45
        ]

        print(
            f"R=4.5, broj tacaka: {len(arc45)}"
        )

        print(
            f"R=4.5, maksimalna radijalna greska: "
            f"{max(radial_errors):.9f} m"
        )
        inner45 = []
        outer45 = []

        for p in arc45:
            dx = p[0] - center45[0]
            dy = p[1] - center45[1]

            inner45.append((
                center45[0] + dx / 4.5 * 1.5,
                center45[1] + dy / 4.5 * 1.5
            ))

            outer45.append((
                center45[0] + dx / 4.5 * 7.5,
                center45[1] + dy / 4.5 * 7.5
            ))

        widths = [
            math.dist(a, b)
            for a, b in zip(inner45, outer45)
        ]

        print(f"Minimalna sirina: {min(widths):.6f} m")
        print(f"Maksimalna sirina: {max(widths):.6f} m")
        road_polygon45 = outer45 + list(reversed(inner45))

        print(
            f"Broj tacaka poligona: {len(road_polygon45)}"
        )

        print(
            "Samopresecanje:",
            polygon_self_intersects(road_polygon45)
        )
        from hairpin_geometry import signed_polygon_area

        theoretical_area = (
            math.radians(124.58) / 2
            * (7.5**2 - 1.5**2)
        )

        polygon_area = abs(
            signed_polygon_area(road_polygon45)
        )

        print(f"Teorijska povrsina: {theoretical_area:.3f} m2")
        print(f"Povrsina poligona: {polygon_area:.3f} m2")
        print(f"Razlika: {theoretical_area - polygon_area:.3f} m2")
        poly45, triangles45 = build_validated_polygon(
            road_polygon45
        )

        print(f"Broj temena: {len(poly45)}")
        print(f"Broj trouglova: {len(triangles45)}")
        print("Triangulacija: VALIDNA")
        triangle_areas = [
            signed_polygon_area([
                poly45[a],
                poly45[b],
                poly45[c]
            ])
            for a, b, c in triangles45
        ]

        print(
            "Najmanja potpisana povrsina trougla:",
            f"{min(triangle_areas):.6f} m2"
        )

        print(
            "Najveca potpisana povrsina trougla:",
            f"{max(triangle_areas):.6f} m2"
        )
        total_triangle_area = sum(triangle_areas)
        polygon_area45 = abs(signed_polygon_area(poly45))

        print(f"Zbir povrsina trouglova: {total_triangle_area:.6f} m2")
        print(f"Povrsina poligona: {polygon_area45:.6f} m2")
        print(
            f"Razlika: "
            f"{abs(total_triangle_area - polygon_area45):.9f} m2"
        )
        print(
            "Sirina ulaznog spoja:",
            f"{math.dist(inner45[0], outer45[0]):.6f} m"
        )

        print(
            "Sirina izlaznog spoja:",
            f"{math.dist(inner45[-1], outer45[-1]):.6f} m"
        )
        tangent_in45 = foot_on_line(
            center45,
            xy[186],
            xy[187]
        )
        mid_in = (
            (inner45[0][0] + outer45[0][0]) / 2,
            (inner45[0][1] + outer45[0][1]) / 2
        )

        print(
            "Osa do sredine ulaznog spoja:",
            f"{math.dist(tangent_in45, mid_in):.9f} m"
        )
        tangent_out45 = foot_on_line(
            center45,
            xy[188],
            xy[189]
        )

        mid_out = (
            (inner45[-1][0] + outer45[-1][0]) / 2,
            (inner45[-1][1] + outer45[-1][1]) / 2
        )

        print(
            "Osa do sredine izlaznog spoja:",
            f"{math.dist(tangent_out45, mid_out):.9f} m"
        )
        road_dx = xy[187][0] - xy[186][0]
        road_dy = xy[187][1] - xy[186][1]

        width_dx = outer45[0][0] - inner45[0][0]
        width_dy = outer45[0][1] - inner45[0][1]

        dot = road_dx * width_dx + road_dy * width_dy

        print(
            "Ulazni spoj - skalarni proizvod:",
            f"{dot:.9f}"
        )
        road_dx = xy[189][0] - xy[188][0]
        road_dy = xy[189][1] - xy[188][1]

        width_dx = outer45[-1][0] - inner45[-1][0]
        width_dy = outer45[-1][1] - inner45[-1][1]

        dot_out = road_dx * width_dx + road_dy * width_dy

        print(
            "Izlazni spoj - skalarni proizvod:",
            f"{dot_out:.9f}"
        )
        dx = xy[187][0] - xy[186][0]
        dy = xy[187][1] - xy[186][1]

        length = math.hypot(dx, dy)

        straight_inner_in = (
            tangent_in45[0] - 3.0 * dy / length,
            tangent_in45[1] + 3.0 * dx / length
        )

        gap_inner_in = math.dist(
            straight_inner_in,
            inner45[0]
        )

        print(
            "Ulaz - spoj unutrasnje ivice:",
            f"{gap_inner_in:.9f} m"
        )
        straight_outer_in = (
            tangent_in45[0] + 3.0 * dy / length,
            tangent_in45[1] - 3.0 * dx / length
        )

        gap_outer_in = math.dist(
            straight_outer_in,
            outer45[0]
        )

        print(
            "Ulaz - spoj spoljasnje ivice:",
            f"{gap_outer_in:.9f} m"
        )
        dx_out = xy[189][0] - xy[188][0]
        dy_out = xy[189][1] - xy[188][1]

        length_out = math.hypot(dx_out, dy_out)

        straight_inner_out = (
            tangent_out45[0] - 3.0 * dy_out / length_out,
            tangent_out45[1] + 3.0 * dx_out / length_out
        )

        gap_inner_out = math.dist(
            straight_inner_out,
            inner45[-1]
        )

        print(
            "Izlaz - spoj unutrasnje ivice:",
            f"{gap_inner_out:.9f} m"
        )
        straight_outer_out = (
            tangent_out45[0] + 3.0 * dy_out / length_out,
            tangent_out45[1] - 3.0 * dx_out / length_out
        )

        gap_outer_out = math.dist(
            straight_outer_out,
            outer45[-1]
        )

        print(
            "Izlaz - spoj spoljasnje ivice:",
            f"{gap_outer_out:.9f} m"
        )
        straight_angle = math.atan2(
            xy[187][1] - xy[186][1],
            xy[187][0] - xy[186][0]
        )

        arc_angle = math.atan2(
            inner45[1][1] - inner45[0][1],
            inner45[1][0] - inner45[0][0]
        )

        angle_diff = math.degrees(
            math.atan2(
                math.sin(arc_angle - straight_angle),
                math.cos(arc_angle - straight_angle)
            )
        )

        print(
            "Ulaz - ugao prelaza unutrasnje ivice:",
            f"{angle_diff:.6f} stepeni"
        )
        outer_arc_angle = math.atan2(
            outer45[1][1] - outer45[0][1],
            outer45[1][0] - outer45[0][0]
        )

        outer_angle_diff = math.degrees(
            math.atan2(
                math.sin(outer_arc_angle - straight_angle),
                math.cos(outer_arc_angle - straight_angle)
            )
        )

        print(
            "Ulaz - ugao prelaza spoljasnje ivice:",
            f"{outer_angle_diff:.6f} stepeni"
        )
        exit_straight_angle = math.atan2(
            xy[189][1] - xy[188][1],
            xy[189][0] - xy[188][0]
        )

        exit_arc_angle = math.atan2(
            inner45[-1][1] - inner45[-2][1],
            inner45[-1][0] - inner45[-2][0]
        )

        exit_angle_diff = math.degrees(
            math.atan2(
                math.sin(exit_straight_angle - exit_arc_angle),
                math.cos(exit_straight_angle - exit_arc_angle)
            )
        )

        print(
            "Izlaz - ugao prelaza unutrasnje ivice:",
            f"{exit_angle_diff:.6f} stepeni"
        )
        exit_outer_arc_angle = math.atan2(
            outer45[-1][1] - outer45[-2][1],
            outer45[-1][0] - outer45[-2][0]
        )

        exit_outer_angle_diff = math.degrees(
            math.atan2(
                math.sin(exit_straight_angle - exit_outer_arc_angle),
                math.cos(exit_straight_angle - exit_outer_arc_angle)
            )
        )

        print(
            "Izlaz - ugao prelaza spoljasnje ivice:",
            f"{exit_outer_angle_diff:.6f} stepeni"
        )
        approach_length = math.dist(
            xy[186],
            tangent_in45
        )

        print(
            "Duzina pravolinijskog prilaza:",
            f"{approach_length:.6f} m"
        )

        print(
            "Duzina segmenta P186-P187:",
            f"{math.dist(xy[186], xy[187]):.6f} m"
        )
        exit_length = math.dist(
            tangent_out45,
            xy[189]
        )

        full_exit_length = math.dist(
            xy[188],
            xy[189]
        )

        print(
            "Duzina pravolinijskog izlaza:",
            f"{exit_length:.6f} m"
        )

        print(
            "Duzina segmenta P188-P189:",
            f"{full_exit_length:.6f} m"
        )

        print(
            "Preostalo od P188 do tangencije:",
            f"{full_exit_length - exit_length:.6f} m"
        )
        t_entry = projection_t(
            tangent_in45,
            xy[186],
            xy[187]
        )

        t_exit = projection_t(
            tangent_out45,
            xy[188],
            xy[189]
        )

        print(f"Ulaz - parametar tangencije: {t_entry:.6f}")
        print(f"Izlaz - parametar tangencije: {t_exit:.6f}")

        print(
            "Obe tangencije unutar segmenata:",
            0.0 <= t_entry <= 1.0
            and 0.0 <= t_exit <= 1.0
        )
        straight_inner_start = (
            xy[186][0] - 3.0 * dy / length,
            xy[186][1] + 3.0 * dx / length
        )

        straight_outer_start = (
            xy[186][0] + 3.0 * dy / length,
            xy[186][1] - 3.0 * dx / length
        )

        approach_polygon = [
            straight_inner_start,
            straight_inner_in,
            straight_outer_in,
            straight_outer_start
        ]

        print(
            "Prilaz - samopresecanje:",
            polygon_self_intersects(approach_polygon)
        )

        print(
            "Prilaz - povrsina:",
            f"{abs(signed_polygon_area(approach_polygon)):.6f} m2"
        )
        straight_inner_end = (
            xy[189][0] - 3.0 * dy_out / length_out,
            xy[189][1] + 3.0 * dx_out / length_out
        )

        straight_outer_end = (
            xy[189][0] + 3.0 * dy_out / length_out,
            xy[189][1] - 3.0 * dx_out / length_out
        )

        exit_polygon = [
            straight_inner_out,
            straight_inner_end,
            straight_outer_end,
            straight_outer_out
        ]

        print(
            "Izlaz - samopresecanje:",
            polygon_self_intersects(exit_polygon)
        )

        print(
            "Izlaz - povrsina:",
            f"{abs(signed_polygon_area(exit_polygon)):.6f} m2"
        )
        crossings = 0

        for a in range(len(approach_polygon)):
            p1 = approach_polygon[a]
            p2 = approach_polygon[(a + 1) % len(approach_polygon)]

            for b in range(len(road_polygon45)):
                q1 = road_polygon45[b]
                q2 = road_polygon45[(b + 1) % len(road_polygon45)]

                if segments_properly_cross(p1, p2, q1, q2):
                    crossings += 1

        print(
            "Prilaz i kruzni deo - nepravilna ukrstanja:",
            crossings
        )
        approach_triangles = [
            [approach_polygon[0], approach_polygon[1], approach_polygon[2]],
            [approach_polygon[0], approach_polygon[2], approach_polygon[3]]
        ]

        overlap_count = 0

        for approach_tri in approach_triangles:
            for tri in triangles45:
                arc_tri = [poly45[k] for k in tri]

                if triangles_overlap(approach_tri, arc_tri):
                    overlap_count += 1

        print(
            "Prilaz i kruzni deo - preklapanja trouglova:",
            overlap_count
        )
        exit_triangles = [
            [exit_polygon[0], exit_polygon[1], exit_polygon[2]],
            [exit_polygon[0], exit_polygon[2], exit_polygon[3]]
        ]

        exit_overlap_count = 0

        for exit_tri in exit_triangles:
            for tri in triangles45:
                arc_tri = [poly45[k] for k in tri]

                if triangles_overlap(exit_tri, arc_tri):
                    exit_overlap_count += 1

        print(
            "Izlaz i kruzni deo - preklapanja trouglova:",
            exit_overlap_count
        )
        full_road_polygon = (
            [straight_inner_start]
            + inner45
            + [straight_inner_end, straight_outer_end]
            + list(reversed(outer45))
            + [straight_outer_start]
        )

        print(
            "Ukupan broj temena:",
            len(full_road_polygon)
        )

        print(
            "Kompletan kolovoz - samopresecanje:",
            polygon_self_intersects(full_road_polygon)
        )

        print(
            "Kompletan kolovoz - povrsina:",
            f"{abs(signed_polygon_area(full_road_polygon)):.6f} m2"
        )
        try:
            full_poly, full_triangles = build_validated_polygon(
                full_road_polygon
            )

            print("Kompletan kolovoz - triangulacija: VALIDNA")
            print("Broj temena:", len(full_poly))
            print("Broj trouglova:", len(full_triangles))

        except ValueError as e:
            print("Kompletan kolovoz - triangulacija: NEVALIDNA")
            print("Razlog:", e)
        full_triangle_area = sum(
            abs(signed_polygon_area([
                full_poly[a],
                full_poly[b],
                full_poly[c]
            ]))
            for a, b, c in full_triangles
        )

        full_polygon_area = abs(
            signed_polygon_area(full_poly)
        )

        print(
            "Povrsina 54 trougla:",
            f"{full_triangle_area:.6f} m2"
        )

        print(
            "Povrsina kompletnog poligona:",
            f"{full_polygon_area:.6f} m2"
        )

        print(
            "Razlika povrsina:",
            f"{abs(full_triangle_area - full_polygon_area):.9f} m2"
        )













for n in range(185, 190):
    a = xy[n]
    b = xy[n + 1]

    angle = math.degrees(math.atan2(
        b[1] - a[1],
        b[0] - a[0]
    ))

    angles.append(angle)

total_turn = 0.0

for a1, a2 in zip(angles, angles[1:]):
    delta = (a2 - a1 + 180) % 360 - 180
    total_turn += delta
print("\nUKUPNO SKRETANJE SERPENTINA")

for i, j, direction in STELVIO_HAIRPINS:
    angles = []

    for n in range(i - 2, j + 2):
        a = xy[n]
        b = xy[n + 1]

        angle = math.degrees(math.atan2(
            b[1] - a[1],
            b[0] - a[0]
        ))

        angles.append(angle)

    total_turn = 0.0

    for a1, a2 in zip(angles, angles[1:]):
        delta = (a2 - a1 + 180) % 360 - 180
        total_turn += delta

    print(
        f"P{i}-P{j}: {direction}, "
        f"ukupno={total_turn:+.2f}"
    )
print("\nCENTRI SERPENTINA - R = 4.5 m")

for i, j, direction in STELVIO_HAIRPINS:
    geometry = {
        "points": [
            xy[i - 1],
            xy[i],
            xy[j],
            xy[j + 1]
        ],
        "direction": direction
    }

    center = inner_intersection(
        geometry,
        distance=4.5
    )

    print(
        f"P{i}-{j} ({direction}):",
        "OK" if center is not None else "NEMA CENTRA"
    )
print("\nTANGENCIJE SERPENTINA - R = 4.5 m")

for i, j, direction in STELVIO_HAIRPINS:
    geometry = {
        "points": [
            xy[i - 1],
            xy[i],
            xy[j],
            xy[j + 1]
        ],
        "direction": direction
    }

    center = inner_intersection(
        geometry,
        distance=4.5
    )

    if center is None:
        print(f"P{i}-{j}: NEMA CENTRA")
        continue

    t_in = projection_t(
        center,
        xy[i - 1],
        xy[i]
    )

    t_out = projection_t(
        center,
        xy[j],
        xy[j + 1]
    )

    valid = (
        0.0 <= t_in <= 1.0
        and 0.0 <= t_out <= 1.0
    )

    print(
        f"P{i}-{j}: "
        f"ulaz={t_in:.3f}, "
        f"izlaz={t_out:.3f}, "
        f"{'OK' if valid else 'PROBLEM'}"
    )
    print("\nPROBLEMATICNE SERPENTINE - R = 3.0 m")

for i, j, direction in STELVIO_HAIRPINS:
    if i not in (411, 489):
        continue

    geometry = {
        "points": [
            xy[i - 1],
            xy[i],
            xy[j],
            xy[j + 1]
        ],
        "direction": direction
    }

    center = inner_intersection(
        geometry,
        distance=3.0
    )

    if center is None:
        print(f"P{i}-{j}: NEMA CENTRA")
        continue

    t_in = projection_t(
        center,
        xy[i - 1],
        xy[i]
    )

    t_out = projection_t(
        center,
        xy[j],
        xy[j + 1]
    )

    print(
        f"P{i}-{j}: "
        f"ulaz={t_in:.3f}, "
        f"izlaz={t_out:.3f}"
    )
print("\nISPITIVANJE POLUPRECNIKA")

for i, j, direction in STELVIO_HAIRPINS:
    if i not in (411, 489):
        continue

    print(f"\nSerpentina P{i}-{j}")

    geometry = {
        "points": [
            xy[i - 1],
            xy[i],
            xy[j],
            xy[j + 1]
        ],
        "direction": direction
    }

    for radius in (3.1, 3.25, 3.5, 3.75, 4.0, 4.25, 4.5):
        center = inner_intersection(
            geometry,
            distance=radius
        )

        if center is None:
            print(f"R={radius:.2f}: NEMA CENTRA")
            continue

        t_in = projection_t(
            center, xy[i - 1], xy[i]
        )

        t_out = projection_t(
            center, xy[j], xy[j + 1]
        )

        valid = (
            0 <= t_in <= 1
            and 0 <= t_out <= 1
        )

        print(
            f"R={radius:.2f}: "
            f"ulaz={t_in:.3f}, "
            f"izlaz={t_out:.3f}, "
            f"{'OK' if valid else 'PROBLEM'}"
        )
print("\nGRANICNI POLUPRECNICI")

for i, j, direction in STELVIO_HAIRPINS:
    if i not in (411, 489):
        continue

    geometry = {
        "points": [
            xy[i - 1],
            xy[i],
            xy[j],
            xy[j + 1]
        ],
        "direction": direction
    }

    low = 3.5
    high = 3.75

    for _ in range(40):
        radius = (low + high) / 2

        center = inner_intersection(
            geometry,
            distance=radius
        )

        t_in = projection_t(
            center,
            xy[i - 1],
            xy[i]
        )

        if t_in >= 0:
            low = radius
        else:
            high = radius

    print(
        f"P{i}-{j}: "
        f"R_max={low:.6f} m, "
        f"R_unutrasnji={low - 3.0:.6f} m"
    )

print("\nP187-P188: lokalni uglovi")

for n in range(184, 191):
    a = xy[n]
    b = xy[n + 1]

    angle = math.degrees(math.atan2(
        b[1] - a[1],
        b[0] - a[0]
    ))

    print(f"P{n}-P{n+1}: {angle:.2f}")

distance = math.dist(xy[185], xy[190])

print(
    f"P185-P190: {distance:.2f} m"
)



entry = segment_angle(xy[186], xy[187])
middle = segment_angle(xy[187], xy[188])
exit_angle = segment_angle(xy[188], xy[189])

print(f"Ulaz -> sredina: {angle_change(entry, middle):+.2f}")
print(f"Sredina -> izlaz: {angle_change(middle, exit_angle):+.2f}")
print("\nNEDOSTAJUCA DUZINA PRILAZA - R = 4.5 m")

for i, j, direction in STELVIO_HAIRPINS:
    if i not in (411, 489):
        continue

    geometry = {
        "points": [
            xy[i - 1],
            xy[i],
            xy[j],
            xy[j + 1]
        ],
        "direction": direction
    }

    center = inner_intersection(
        geometry,
        distance=4.5
    )

    t_in = projection_t(
        center,
        xy[i - 1],
        xy[i]
    )

    segment_length = math.dist(
        xy[i - 1],
        xy[i]
    )

    missing_length = max(
        0.0,
        -t_in * segment_length
    )

    print(
        f"P{i}-{j}: "
        f"segment={segment_length:.3f} m, "
        f"nedostaje={missing_length:.3f} m"
    )
print("\nPROMENA PRAVCA PRE PRILAZA")

for i in (411, 489):
    a = xy[i - 2]
    b = xy[i - 1]
    c = xy[i]

    angle_previous = math.atan2(
        b[1] - a[1],
        b[0] - a[0]
    )

    angle_approach = math.atan2(
        c[1] - b[1],
        c[0] - b[0]
    )

    angle_diff = math.degrees(
        math.atan2(
            math.sin(angle_approach - angle_previous),
            math.cos(angle_approach - angle_previous)
        )
    )

    previous_length = math.dist(a, b)

    print(
        f"P{i}-{i+1}: "
        f"prethodni_segment={previous_length:.3f} m, "
        f"promena_pravca={angle_diff:+.3f} stepeni"
    )
print("\nODSTUPANJE TANGENCIJE OD GPX TRASE")

for i, j, direction in STELVIO_HAIRPINS:
    if i not in (411, 489):
        continue

    geometry = {
        "points": [
            xy[i - 1],
            xy[i],
            xy[j],
            xy[j + 1]
        ],
        "direction": direction
    }

    center = inner_intersection(
        geometry,
        distance=4.5
    )

    a = xy[i - 1]
    b = xy[i]

    dx = b[0] - a[0]
    dy = b[1] - a[1]
    length = math.hypot(dx, dy)

    # Projekcija centra na beskonačni prilazni pravac
    t = projection_t(center, a, b)

    tangent = (
        a[0] + t * dx,
        a[1] + t * dy
    )

    previous_a = xy[i - 2]
    previous_b = xy[i - 1]

    deviation = distance_to_segment(
        tangent,
        previous_a,
        previous_b
    )

    print(
        f"P{i}-{j}: "
        f"odstupanje={deviation:.3f} m"
    )
print("\nPOLOZAJ TANGENCIJE PREMA PRETHODNOM SEGMENTU")

for i, j, direction in STELVIO_HAIRPINS:
    if i not in (411, 489):
        continue

    geometry = {
        "points": [
            xy[i - 1],
            xy[i],
            xy[j],
            xy[j + 1]
        ],
        "direction": direction
    }

    center = inner_intersection(
        geometry,
        distance=4.5
    )

    a = xy[i - 1]
    b = xy[i]

    t = projection_t(center, a, b)

    tangent = (
        a[0] + t * (b[0] - a[0]),
        a[1] + t * (b[1] - a[1])
    )

    t_previous = projection_t(
        tangent,
        xy[i - 2],
        xy[i - 1]
    )

    print(
        f"P{i}-{j}: "
        f"t_prethodni={t_previous:.6f}, "
        f"unutar={0 <= t_previous <= 1}"
    )
print("\nPOLOZAJ PROJEKCIJE TANGENCIJE")

for i, j, direction in STELVIO_HAIRPINS:
    if i not in (411, 489):
        continue

    geometry = {
        "points": [
            xy[i - 1],
            xy[i],
            xy[j],
            xy[j + 1]
        ],
        "direction": direction
    }

    center = inner_intersection(
        geometry,
        distance=4.5
    )

    a = xy[i - 1]
    b = xy[i]

    t = projection_t(center, a, b)

    tangent = (
        a[0] + t * (b[0] - a[0]),
        a[1] + t * (b[1] - a[1])
    )

    previous_a = xy[i - 2]
    previous_b = xy[i - 1]

    t_previous = projection_t(
        tangent,
        previous_a,
        previous_b
    )

    previous_length = math.dist(
        previous_a,
        previous_b
    )

    distance_before_end = (
        1.0 - t_previous
    ) * previous_length

    print(
        f"P{i}-{j}: "
        f"projekcija_pre_P{i-1}="
        f"{distance_before_end:.3f} m"
    )
print("\nPOTPISANO ODSTUPANJE TANGENCIJE")

for i, j, direction in STELVIO_HAIRPINS:
    if i not in (411, 489):
        continue

    geometry = {
        "points": [
            xy[i - 1],
            xy[i],
            xy[j],
            xy[j + 1]
        ],
        "direction": direction
    }

    center = inner_intersection(
        geometry,
        distance=4.5
    )

    a = xy[i - 1]
    b = xy[i]

    t = projection_t(center, a, b)

    tangent = (
        a[0] + t * (b[0] - a[0]),
        a[1] + t * (b[1] - a[1])
    )

    p = xy[i - 2]
    q = xy[i - 1]

    dx = q[0] - p[0]
    dy = q[1] - p[1]

    signed_offset = (
        dx * (tangent[1] - p[1])
        - dy * (tangent[0] - p[0])
    ) / math.hypot(dx, dy)

    print(
        f"P{i}-{j}: "
        f"odstupanje={signed_offset:+.3f} m, "
        f"strana={'LEVO' if signed_offset > 0 else 'DESNO'}"
    )
print("\nRASPOLOZIVA DUZINA PRE TANGENCIJE")

for i, j, direction in STELVIO_HAIRPINS:
    if i not in (411, 489):
        continue

    geometry = {
        "points": [
            xy[i - 1],
            xy[i],
            xy[j],
            xy[j + 1]
        ],
        "direction": direction
    }

    center = inner_intersection(
        geometry,
        distance=4.5
    )

    a = xy[i - 1]
    b = xy[i]

    t = projection_t(center, a, b)

    tangent = (
        a[0] + t * (b[0] - a[0]),
        a[1] + t * (b[1] - a[1])
    )

    previous_a = xy[i - 2]
    previous_b = xy[i - 1]

    t_previous = projection_t(
        tangent,
        previous_a,
        previous_b
    )

    previous_length = math.dist(
        previous_a,
        previous_b
    )

    available_length = t_previous * previous_length

    print(
        f"P{i}-{j}: "
        f"raspolozivo={available_length:.3f} m"
    )
print("\nPOCETAK PRELAZA - 20 m PRE TANGENCIJE")

transition_length = 20.0

for i, j, direction in STELVIO_HAIRPINS:
    if i not in (411, 489):
        continue

    geometry = {
        "points": [
            xy[i - 1], xy[i],
            xy[j], xy[j + 1]
        ],
        "direction": direction
    }

    center = inner_intersection(
        geometry,
        distance=4.5
    )

    a = xy[i - 1]
    b = xy[i]

    t = projection_t(center, a, b)

    tangent = (
        a[0] + t * (b[0] - a[0]),
        a[1] + t * (b[1] - a[1])
    )

    p = xy[i - 2]
    q = xy[i - 1]

    previous_length = math.dist(p, q)

    t_previous = projection_t(tangent, p, q)

    t_start = t_previous - transition_length / previous_length

    start_inside = 0.0 <= t_start <= 1.0

    print(
        f"P{i}-{j}: "
        f"t_start={t_start:.6f}, "
        f"unutar={start_inside}"
    )
print("\nUGAO IZMEDJU TANGENTI PRELAZA")

for i in (411, 489):
    p = xy[i - 2]
    q = xy[i - 1]
    r = xy[i]

    angle_start = math.atan2(
        q[1] - p[1],
        q[0] - p[0]
    )

    angle_end = math.atan2(
        r[1] - q[1],
        r[0] - q[0]
    )

    delta = math.degrees(
        math.atan2(
            math.sin(angle_end - angle_start),
            math.cos(angle_end - angle_start)
        )
    )

    print(
        f"P{i}-{i+1}: "
        f"promena_tangente={delta:+.6f} stepeni"
    )
i, j, direction = 411, 412, "LEFT"

geometry = {
    "points": [xy[i-1], xy[i], xy[j], xy[j+1]],
    "direction": direction
}

center = inner_intersection(geometry, distance=4.5)

a = xy[i-1]
b = xy[i]

t = projection_t(center, a, b)

P3 = (
    a[0] + t * (b[0] - a[0]),
    a[1] + t * (b[1] - a[1])
)

p = xy[i-2]
q = xy[i-1]

length = math.dist(p, q)
ux = (q[0] - p[0]) / length
uy = (q[1] - p[1]) / length

t_previous = projection_t(P3, p, q)

P0 = (
    p[0] + (t_previous * length - 20.0) * ux,
    p[1] + (t_previous * length - 20.0) * uy
)

end_length = math.dist(a, b)
vx = (b[0] - a[0]) / end_length
vy = (b[1] - a[1]) / end_length

# Probna duzina kontrolnih rucica
handle = math.dist(P0, P3) / 3.0

P1 = (
    P0[0] + handle * ux,
    P0[1] + handle * uy
)

P2 = (
    P3[0] - handle * vx,
    P3[1] - handle * vy
)

print("P411-412 - duzina tetive:", f"{math.dist(P0, P3):.6f} m")
print("P411-412 - duzina rucice:", f"{handle:.6f} m")
print("P411-412 - kontrolne tacke:", P0, P1, P2, P3)
# Prvi izvod Bezierove krive u P3
d1x = 3.0 * (P3[0] - P2[0])
d1y = 3.0 * (P3[1] - P2[1])

# Drugi izvod u P3
d2x = 6.0 * (P3[0] - 2.0 * P2[0] + P1[0])
d2y = 6.0 * (P3[1] - 2.0 * P2[1] + P1[1])

# Potpisana zakrivljenost
kappa_bezier = (
    (d1x * d2y - d1y * d2x)
    / (d1x * d1x + d1y * d1y) ** 1.5
)

kappa_circle = 1.0 / 4.5

print(
    "Bezier - zakrivljenost na izlazu:",
    f"{kappa_bezier:.6f} 1/m"
)

print(
    "Kruznica - zakrivljenost:",
    f"{kappa_circle:.6f} 1/m"
)

print(
    "Razlika zakrivljenosti:",
    f"{abs(kappa_bezier - kappa_circle):.6f} 1/m"
)
# Jedinicna normala na zavrsnu tangentu
nx = -vy
ny = vx

# Trenutni vektor P1 - P2
wx = P1[0] - P2[0]
wy = P1[1] - P2[1]

current_normal = wx * nx + wy * ny

# Potrebna normalna komponenta za kappa = 1/R
target_normal = (
    kappa_circle * 1.5 * handle * handle
)

correction = target_normal - current_normal

print(
    "Trenutna normalna komponenta:",
    f"{current_normal:.6f} m"
)

print(
    "Potrebna normalna komponenta:",
    f"{target_normal:.6f} m"
)

print(
    "Potrebna korekcija P1:",
    f"{correction:.6f} m"
)
# P0, P1, P3, vx, vy i kappa_circle vec postoje.

# Normalna komponenta vektora P1 - P3
normal_component = (
    (P1[0] - P3[0]) * (-vy)
    + (P1[1] - P3[1]) * vx
)

print(
    "Normalna komponenta P1-P3:",
    f"{normal_component:.6f} m"
)

if normal_component > 0:
    required_handle = math.sqrt(
        2.0 * normal_component
        / (3.0 * kappa_circle)
    )

    print(
        "Potrebna zavrsna rucica:",
        f"{required_handle:.6f} m"
    )
else:
    print(
        "Sa postojecim P1 nije moguce dobiti "
        "pozitivnu ciljnu zakrivljenost."
    )
P2_new = (
    P3[0] - required_handle * vx,
    P3[1] - required_handle * vy
)

# Prvi izvod na kraju nove Bezierove krive
d1x_new = 3.0 * (P3[0] - P2_new[0])
d1y_new = 3.0 * (P3[1] - P2_new[1])

# Drugi izvod na kraju
d2x_new = 6.0 * (
    P3[0] - 2.0 * P2_new[0] + P1[0]
)
d2y_new = 6.0 * (
    P3[1] - 2.0 * P2_new[1] + P1[1]
)

kappa_new = (
    (d1x_new * d2y_new - d1y_new * d2x_new)
    / (d1x_new**2 + d1y_new**2)**1.5
)

print(
    "Nova zakrivljenost Bezier:",
    f"{kappa_new:.9f} 1/m"
)

print(
    "Zakrivljenost kruznice:",
    f"{kappa_circle:.9f} 1/m"
)

print(
    "Razlika:",
    f"{abs(kappa_new - kappa_circle):.9f} 1/m"
)
print("\nZAKRIVLJENOST DUZ BEZIEROVE KRIVE")

for step in range(11):
    t = step / 10.0
    u = 1.0 - t

    # Prvi izvod
    dx = 3 * (
        u*u * (P1[0] - P0[0])
        + 2*u*t * (P2_new[0] - P1[0])
        + t*t * (P3[0] - P2_new[0])
    )

    dy = 3 * (
        u*u * (P1[1] - P0[1])
        + 2*u*t * (P2_new[1] - P1[1])
        + t*t * (P3[1] - P2_new[1])
    )

    # Drugi izvod
    ddx = 6 * (
        u * (P2_new[0] - 2*P1[0] + P0[0])
        + t * (P3[0] - 2*P2_new[0] + P1[0])
    )

    ddy = 6 * (
        u * (P2_new[1] - 2*P1[1] + P0[1])
        + t * (P3[1] - 2*P2_new[1] + P1[1])
    )

    speed = math.hypot(dx, dy)

    kappa = (
        (dx * ddy - dy * ddx) / speed**3
        if speed > 1e-12 else float("nan")
    )

    print(f"t={t:.1f}  kappa={kappa:+.6f} 1/m")
def bezier_point(t):
    u = 1.0 - t
    return (
        u**3 * P0[0]
        + 3*u*u*t * P1[0]
        + 3*u*t*t * P2_new[0]
        + t**3 * P3[0],

        u**3 * P0[1]
        + 3*u*u*t * P1[1]
        + 3*u*t*t * P2_new[1]
        + t**3 * P3[1]
    )


length_bezier = 0.0
previous = bezier_point(0.0)

for step in range(1, 1001):
    t = step / 1000.0
    current = bezier_point(t)

    length_bezier += math.dist(previous, current)
    previous = current

print(
    "Stvarna duzina Bezierove krive:",
    f"{length_bezier:.6f} m"
)

print(
    "Odnos duzine krive i tetive:",
    f"{length_bezier / math.dist(P0, P3):.6f}"
)
max_kappa = 0.0
max_t = None
signed_kappa_at_max = None

max_deviation = 0.0
max_deviation_t = None
signed_deviation = 0.0

for step in range(1001):
    t = step / 1000.0

    point = bezier_point(t)

    # Potpisano bocno odstupanje od pravca P409-P410
    deviation = (
        ux * (point[1] - p[1])
        - uy * (point[0] - p[0])
    )

    if abs(deviation) > max_deviation:
        max_deviation = abs(deviation)
        max_deviation_t = t
        signed_deviation = deviation

print(
    "Najvece bocno odstupanje:",
    f"{max_deviation:.6f} m"
)

print(
    "Pozicija maksimuma:",
    f"t={max_deviation_t:.3f}"
)

print(
    "Smer odstupanja:",
    "LEVO" if signed_deviation > 0 else "DESNO"
)
# Pocetna zakrivljenost Bezierove krive

d1x = 3 * (P1[0] - P0[0])
d1y = 3 * (P1[1] - P0[1])

d2x = 6 * (P2_new[0] - 2*P1[0] + P0[0])
d2y = 6 * (P2_new[1] - 2*P1[1] + P0[1])

kappa_start = (
    (d1x*d2y - d1y*d2x)
    / math.hypot(d1x, d1y)**3
)

radius_start = (
    1.0 / abs(kappa_start)
    if abs(kappa_start) > 1e-12
    else float("inf")
)

print("Pocetna zakrivljenost:", f"{kappa_start:+.9f} 1/m")
print("Pocetni lokalni radijus:", f"{radius_start:.6f} m")
print("Zakrivljenost pravca:", "0.000000000 1/m")
# Presek pocetne i zavrsne tangente

intersection = line_intersection(
    P0,
    (P0[0] + ux, P0[1] + uy),
    P3,
    (P3[0] + vx, P3[1] + vy)
)

print("\nPRESEK TANGENTI")

if intersection is None:
    print("Tangente su paralelne.")
else:
    print(
        "Udaljenost preseka od P0:",
        f"{math.dist(P0, intersection):.6f} m"
    )

    print(
        "Udaljenost preseka od P3:",
        f"{math.dist(P3, intersection):.6f} m"
    )

    forward_start = (
        (intersection[0] - P0[0]) * ux
        + (intersection[1] - P0[1]) * uy
    )

    backward_end = (
        (P3[0] - intersection[0]) * vx
        + (P3[1] - intersection[1]) * vy
    )

    print("Pocetna rucica napred:", f"{forward_start:.6f} m")
    print("Zavrsna rucica napred:", f"{backward_end:.6f} m")
if intersection is not None:
    dx = intersection[0] - P3[0]
    dy = intersection[1] - P3[1]

    longitudinal = dx * vx + dy * vy
    lateral = -dx * vy + dy * vx

    print("\nPOLOZAJ PRESEKA U ODNOSU NA P3")
    print(f"Uzduzno: {longitudinal:+.6f} m")
    print(f"Poprecno: {lateral:+.6f} m")
# Bezierova kriva petog stepena - pocetak

Q0 = P0

Q1 = (
    Q0[0] + handle * ux,
    Q0[1] + handle * uy
)

Q2 = (
    Q0[0] + 2.0 * handle * ux,
    Q0[1] + 2.0 * handle * uy
)

# Provera kolinearnosti
cross = (
    (Q1[0] - Q0[0]) * (Q2[1] - Q1[1])
    - (Q1[1] - Q0[1]) * (Q2[0] - Q1[0])
)

print("\nBEZIER PETOG STEPENA - POCETAK")
print(f"Q0-Q1: {math.dist(Q0, Q1):.6f} m")

print(f"Q1-Q2: {math.dist(Q1, Q2):.6f} m")
print("KOLINEARNOST:", cross)
# Bezier petog stepena - zavrsne tacke

Q5 = P3

Q4 = (
    Q5[0] - required_handle * vx,
    Q5[1] - required_handle * vy
)

# Provera smera zavrsne tangente
tx = Q5[0] - Q4[0]
ty = Q5[1] - Q4[1]

dot = tx * vx + ty * vy
cross_end = tx * vy - ty * vx

print("\nBEZIER PETOG STEPENA - KRAJ")
print(f"Q4-Q5: {math.dist(Q4, Q5):.6f} m")
print(f"Skalarni proizvod: {dot:.9f}")
print(f"Vektorski proizvod: {cross_end:.9f}")
# Potrebna normalna komponenta za R = 4.5 m
L = math.dist(Q4, Q5)

target_normal = (5.0 / 4.0) * kappa_circle * L**2

# Leva normala zavrsne tangente
nx = -vy
ny = vx

# Q3 postavljamo jednu duzinu rucice iza Q4,
# uz potreban bocni pomeraj.
Q3 = (
    Q4[0] - L * vx + target_normal * nx,
    Q4[1] - L * vy + target_normal * ny
)

actual_normal = (
    (Q3[0] - Q4[0]) * nx
    + (Q3[1] - Q4[1]) * ny
)

print("\nBEZIER PETOG STEPENA - Q3")
print(f"Duzina zavrsne rucice: {L:.6f} m")
print(f"Potrebna normalna komponenta: {target_normal:.6f} m")
print(f"Stvarna normalna komponenta: {actual_normal:.6f} m")
def curvature_from_derivatives(dx, dy, ddx, ddy):
    speed = math.hypot(dx, dy)
    return (dx * ddy - dy * ddx) / speed**3


# Pocetak krive, t = 0
dx0 = 5 * (Q1[0] - Q0[0])
dy0 = 5 * (Q1[1] - Q0[1])

ddx0 = 20 * (Q2[0] - 2*Q1[0] + Q0[0])
ddy0 = 20 * (Q2[1] - 2*Q1[1] + Q0[1])

k0 = curvature_from_derivatives(dx0, dy0, ddx0, ddy0)


# Kraj krive, t = 1
dx5 = 5 * (Q5[0] - Q4[0])
dy5 = 5 * (Q5[1] - Q4[1])

ddx5 = 20 * (Q5[0] - 2*Q4[0] + Q3[0])
ddy5 = 20 * (Q5[1] - 2*Q4[1] + Q3[1])

k5 = curvature_from_derivatives(dx5, dy5, ddx5, ddy5)

print("\nBEZIER 5 - PROVERA ZAKRIVLJENOSTI")
print(f"Pocetna zakrivljenost: {k0:+.9f} 1/m")
print(f"Zavrsna zakrivljenost: {k5:+.9f} 1/m")
print(f"Razlika od kruznice: {abs(k5 - kappa_circle):.9f} 1/m")
Q = [Q0, Q1, Q2, Q3, Q4, Q5]

print("\nBEZIER 5 - ZAKRIVLJENOST DUZ KRIVE")

for step in range(11):
    t = step / 10.0
    u = 1.0 - t

    # Prvi izvod: Bezier stepena 4
    dx = 0.0
    dy = 0.0

    for i in range(5):
        c = 5 * math.comb(4, i) * u**(4-i) * t**i
        dx += c * (Q[i+1][0] - Q[i][0])
        dy += c * (Q[i+1][1] - Q[i][1])

    # Drugi izvod: Bezier stepena 3
    ddx = 0.0
    ddy = 0.0

    for i in range(4):
        c = 20 * math.comb(3, i) * u**(3-i) * t**i

        ddx += c * (
            Q[i+2][0] - 2*Q[i+1][0] + Q[i][0]
        )

        ddy += c * (
            Q[i+2][1] - 2*Q[i+1][1] + Q[i][1]
        )

    speed = math.hypot(dx, dy)

    kappa = (
        (dx*ddy - dy*ddx) / speed**3
        if speed > 1e-12
        else float("nan")
    )

    print(f"t={t:.1f}  kappa={kappa:+.6f} 1/m")
max_abs_kappa = 0.0
max_t = None
max_signed_kappa = None

for step in range(1001):
    t = step / 1000.0
    u = 1.0 - t

    dx = dy = 0.0
    ddx = ddy = 0.0

    for i in range(5):
        c = 5 * math.comb(4, i) * u**(4-i) * t**i
        dx += c * (Q[i+1][0] - Q[i][0])
        dy += c * (Q[i+1][1] - Q[i][1])

    for i in range(4):
        c = 20 * math.comb(3, i) * u**(3-i) * t**i
        ddx += c * (Q[i+2][0] - 2*Q[i+1][0] + Q[i][0])
        ddy += c * (Q[i+2][1] - 2*Q[i+1][1] + Q[i][1])

    speed = math.hypot(dx, dy)

    if speed < 1e-12:
        continue

    kappa = (dx * ddy - dy * ddx) / speed**3

    if abs(kappa) > max_abs_kappa:
        max_abs_kappa = abs(kappa)
        max_signed_kappa = kappa
        max_t = t

print("\nBEZIER 5 - MAKSIMALNA ZAKRIVLJENOST")
print(f"Najveca apsolutna zakrivljenost: {max_abs_kappa:.9f} 1/m")
print(f"Pozicija maksimuma: t={max_t:.3f}")
print(f"Potpisana zakrivljenost: {max_signed_kappa:+.9f} 1/m")
print(f"Najmanji lokalni radijus: {1/max_abs_kappa:.6f} m")
def bezier5_point(t):
    u = 1.0 - t

    x = 0.0
    y = 0.0

    for i in range(6):
        c = math.comb(5, i) * u**(5-i) * t**i
        x += c * Q[i][0]
        y += c * Q[i][1]

    return x, y


max_deviation = 0.0
max_t = 0.0
signed_deviation = 0.0

for step in range(1001):
    t = step / 1000.0
    point = bezier5_point(t)

    deviation = (
        ux * (point[1] - p[1])
        - uy * (point[0] - p[0])
    )

    if abs(deviation) > max_deviation:
        max_deviation = abs(deviation)
        max_t = t
        signed_deviation = deviation

print("\nBEZIER 5 - BOCNO ODSTUPANJE")
print(f"Najvece odstupanje: {max_deviation:.6f} m")
print(f"Pozicija maksimuma: t={max_t:.3f}")
print(
    "Smer:",
    "LEVO" if signed_deviation > 0 else "DESNO"
)
length_bezier5 = 0.0
previous = bezier5_point(0.0)

for step in range(1, 1001):
    t = step / 1000.0
    current = bezier5_point(t)

    length_bezier5 += math.dist(previous, current)
    previous = current

chord_length = math.dist(Q0, Q5)

print("\nBEZIER 5 - DUZINA")
print(f"Duzina krive: {length_bezier5:.6f} m")
print(f"Duzina tetive: {chord_length:.6f} m")
print(f"Razlika: {length_bezier5 - chord_length:.6f} m")
print(f"Odnos: {length_bezier5 / chord_length:.6f}")
# Lokalna GPX polilinija oko serpentine P411-P412
gpx_segments = [
    (xy[409], xy[410]),
    (xy[410], xy[411]),
    (xy[411], xy[412]),
]

max_distance = 0.0
max_distance_t = 0.0

for step in range(1001):
    t = step / 1000.0
    point = bezier5_point(t)

    distance = min(
        distance_to_segment(point, a, b)
        for a, b in gpx_segments
    )

    if distance > max_distance:
        max_distance = distance
        max_distance_t = t

print("\nBEZIER 5 - ODSTUPANJE OD GPX")
print(f"Najvece odstupanje: {max_distance:.6f} m")
print(f"Pozicija maksimuma: t={max_distance_t:.3f}")
min_forward = float("inf")
min_forward_t = None

for step in range(1001):
    t = step / 1000.0
    u = 1.0 - t

    dx = 0.0
    dy = 0.0

    for i in range(5):
        c = 5 * math.comb(4, i) * u**(4-i) * t**i

        dx += c * (Q[i+1][0] - Q[i][0])
        dy += c * (Q[i+1][1] - Q[i][1])

    forward = dx * ux + dy * uy

    if forward < min_forward:
        min_forward = forward
        min_forward_t = t

print("\nBEZIER 5 - KRETANJE UNAPRED")
print(f"Najmanja uzduzna komponenta: {min_forward:.6f} m")
print(f"Pozicija minimuma: t={min_forward_t:.3f}")
print(
    "Rezultat:",
    "NAPRED" if min_forward > 0 else "PROBLEM - POVRATAK"
)
angles = []

for step in range(1001):
    t = step / 1000.0
    u = 1.0 - t

    dx = dy = 0.0

    for i in range(5):
        c = 5 * math.comb(4, i) * u**(4-i) * t**i
        dx += c * (Q[i+1][0] - Q[i][0])
        dy += c * (Q[i+1][1] - Q[i][1])

    angles.append(math.atan2(dy, dx))

total_turn = 0.0

for a, b in zip(angles, angles[1:]):
    delta = math.atan2(
        math.sin(b-a),
        math.cos(b-a)
    )
    total_turn += abs(delta)

net_turn = math.atan2(
    math.sin(angles[-1] - angles[0]),
    math.cos(angles[-1] - angles[0])
)

print("\nBEZIER 5 - PROMENA PRAVCA")
print(f"Ukupno skretanje: {math.degrees(total_turn):.6f} stepeni")
print(f"Neto promena pravca: {math.degrees(net_turn):+.6f} stepeni")
print(f"Visak skretanja: {math.degrees(total_turn-abs(net_turn)):.6f} stepeni")
chord_angle = math.atan2(
    P3[1] - P0[1],
    P3[0] - P0[0]
)

start_angle = math.atan2(uy, ux)
end_angle = math.atan2(vy, vx)

def angle_difference(a, b):
    return math.degrees(
        math.atan2(math.sin(a-b), math.cos(a-b))
    )

print("\nGEOMETRIJA PRELAZA P411-P412")

print(
    "Ugao tetive prema pocetnoj tangenti:",
    f"{angle_difference(chord_angle, start_angle):+.6f} stepeni"
)

print(
    "Zavrsna tangenta prema pocetnoj:",
    f"{angle_difference(end_angle, start_angle):+.6f} stepeni"
)
# Probna kubna Bezierova kriva
# Pocetna rucica = 10 m

trial_handle = 10.0

P1_trial = (
    P0[0] + trial_handle * ux,
    P0[1] + trial_handle * uy
)

# Normalna komponenta za zavrsnu zakrivljenost
normal_trial = (
    (P1_trial[0] - P3[0]) * (-vy)
    + (P1_trial[1] - P3[1]) * vx
)

print("\nKUBNA BEZIER - NOVA POCETNA RUCICA")
print(f"Pocetna rucica: {trial_handle:.6f} m")
print(f"Normalna komponenta: {normal_trial:.6f} m")

if normal_trial > 0:
    end_handle_trial = math.sqrt(
        2.0 * normal_trial / (3.0 * kappa_circle)
    )
    print(f"Potrebna zavrsna rucica: {end_handle_trial:.6f} m")
else:
    print("Nema pozitivnog resenja za zavrsnu rucicu.")
P2_trial = (
    P3[0] - end_handle_trial * vx,
    P3[1] - end_handle_trial * vy
)

angles_trial = []

for step in range(1001):
    t = step / 1000.0
    u = 1.0 - t

    dx = 3.0 * (
        u*u * (P1_trial[0] - P0[0])
        + 2*u*t * (P2_trial[0] - P1_trial[0])
        + t*t * (P3[0] - P2_trial[0])
    )

    dy = 3.0 * (
        u*u * (P1_trial[1] - P0[1])
        + 2*u*t * (P2_trial[1] - P1_trial[1])
        + t*t * (P3[1] - P2_trial[1])
    )

    angles_trial.append(math.atan2(dy, dx))

total_trial = 0.0

for a, b in zip(angles_trial, angles_trial[1:]):
    delta = math.atan2(
        math.sin(b-a),
        math.cos(b-a)
    )
    total_trial += abs(delta)

net_trial = math.atan2(
    math.sin(angles_trial[-1] - angles_trial[0]),
    math.cos(angles_trial[-1] - angles_trial[0])
)

print("\nKUBNA BEZIER - NOVO SKRETANJE")
print(f"Ukupno skretanje: {math.degrees(total_trial):.6f} stepeni")
print(f"Neto skretanje: {math.degrees(net_trial):+.6f} stepeni")
print(
    f"Visak skretanja: "
    f"{math.degrees(total_trial - abs(net_trial)):.6f} stepeni"
)
max_kappa_trial = 0.0
max_t_trial = None
signed_kappa_trial = None

for step in range(1001):
    t = step / 1000.0
    u = 1.0 - t

    dx = 3 * (
        u*u * (P1_trial[0] - P0[0])
        + 2*u*t * (P2_trial[0] - P1_trial[0])
        + t*t * (P3[0] - P2_trial[0])
    )

    dy = 3 * (
        u*u * (P1_trial[1] - P0[1])
        + 2*u*t * (P2_trial[1] - P1_trial[1])
        + t*t * (P3[1] - P2_trial[1])
    )

    ddx = 6 * (
        u * (P2_trial[0] - 2*P1_trial[0] + P0[0])
        + t * (P3[0] - 2*P2_trial[0] + P1_trial[0])
    )

    ddy = 6 * (
        u * (P2_trial[1] - 2*P1_trial[1] + P0[1])
        + t * (P3[1] - 2*P2_trial[1] + P1_trial[1])
    )

    speed = math.hypot(dx, dy)

    if speed < 1e-12:
        continue

    kappa = (dx * ddy - dy * ddx) / speed**3

    if abs(kappa) > max_kappa_trial:
        max_kappa_trial = abs(kappa)
        max_t_trial = t
        signed_kappa_trial = kappa

print("\nNOVA KUBNA KRIVA - ZAKRIVLJENOST")
print(f"Najveca zakrivljenost: {max_kappa_trial:.9f} 1/m")
print(f"Pozicija maksimuma: t={max_t_trial:.3f}")
print(f"Potpisana zakrivljenost: {signed_kappa_trial:+.9f} 1/m")
print(f"Najmanji radijus: {1/max_kappa_trial:.6f} m")
# Pocetna zakrivljenost nove kubne krive

dx0 = 3 * (P1_trial[0] - P0[0])
dy0 = 3 * (P1_trial[1] - P0[1])

ddx0 = 6 * (
    P2_trial[0] - 2*P1_trial[0] + P0[0]
)

ddy0 = 6 * (
    P2_trial[1] - 2*P1_trial[1] + P0[1]
)

kappa_start_trial = (
    (dx0 * ddy0 - dy0 * ddx0)
    / math.hypot(dx0, dy0)**3
)

radius_start_trial = (
    1.0 / abs(kappa_start_trial)
    if abs(kappa_start_trial) > 1e-12
    else float("inf")
)

print("\nNOVA KUBNA KRIVA - POCETAK")
print(f"Pocetna zakrivljenost: {kappa_start_trial:+.9f} 1/m")
print(f"Pocetni lokalni radijus: {radius_start_trial:.6f} m")
print(f"Razlika od pravca: {abs(kappa_start_trial):.9f} 1/m")
def bezier_trial_point(t):
    u = 1.0 - t

    return (
        u**3 * P0[0]
        + 3*u*u*t * P1_trial[0]
        + 3*u*t*t * P2_trial[0]
        + t**3 * P3[0],

        u**3 * P0[1]
        + 3*u*u*t * P1_trial[1]
        + 3*u*t*t * P2_trial[1]
        + t**3 * P3[1]
    )


max_distance_trial = 0.0
max_distance_t = 0.0

for step in range(1001):
    t = step / 1000.0
    point = bezier_trial_point(t)

    distance = min(
        distance_to_segment(point, a, b)
        for a, b in gpx_segments
    )

    if distance > max_distance_trial:
        max_distance_trial = distance
        max_distance_t = t

print("\nNOVA KUBNA KRIVA - ODSTUPANJE OD GPX")
print(f"Najvece odstupanje: {max_distance_trial:.6f} m")
print(f"Pozicija maksimuma: t={max_distance_t:.3f}")
print(f"Razlika prema Bezier 5: {max_distance_trial - 0.402845:+.6f} m")
min_forward = float("inf")
min_forward_t = None

for step in range(1001):
    t = step / 1000.0
    u = 1.0 - t

    dx = 3 * (
        u*u * (P1_trial[0] - P0[0])
        + 2*u*t * (P2_trial[0] - P1_trial[0])
        + t*t * (P3[0] - P2_trial[0])
    )

    dy = 3 * (
        u*u * (P1_trial[1] - P0[1])
        + 2*u*t * (P2_trial[1] - P1_trial[1])
        + t*t * (P3[1] - P2_trial[1])
    )

    forward = dx * ux + dy * uy

    if forward < min_forward:
        min_forward = forward
        min_forward_t = t

print("\nNOVA KUBNA KRIVA - KRETANJE UNAPRED")
print(f"Najmanja projekcija tangente: {min_forward:+.6f}")
print(f"Pozicija minimuma: t={min_forward_t:.3f}")
print(
    "Kretanje unapred:",
    "DA" if min_forward > 0 else "NE"
)
# Kubna Bezierova kriva:
# Broj promena znaka zakrivljenosti

sign_changes = 0
previous_sign = 0
change_positions = []

for step in range(1001):
    t = step / 1000.0
    u = 1.0 - t

    dx = 3 * (
        u*u * (P1_trial[0] - P0[0])
        + 2*u*t * (P2_trial[0] - P1_trial[0])
        + t*t * (P3[0] - P2_trial[0])
    )

    dy = 3 * (
        u*u * (P1_trial[1] - P0[1])
        + 2*u*t * (P2_trial[1] - P1_trial[1])
        + t*t * (P3[1] - P2_trial[1])
    )

    ddx = 6 * (
        u * (P2_trial[0] - 2*P1_trial[0] + P0[0])
        + t * (P3[0] - 2*P2_trial[0] + P1_trial[0])
    )

    ddy = 6 * (
        u * (P2_trial[1] - 2*P1_trial[1] + P0[1])
        + t * (P3[1] - 2*P2_trial[1] + P1_trial[1])
    )

    cross = dx * ddy - dy * ddx

    sign = 1 if cross > 1e-10 else -1 if cross < -1e-10 else 0

    if sign != 0:
        if previous_sign != 0 and sign != previous_sign:
            sign_changes += 1
            change_positions.append(t)

        previous_sign = sign

print("\nKUBNA BEZIER - PROMENE ZAKRIVLJENOSTI")
print(f"Broj promena znaka: {sign_changes}")
print(f"Pozicije promena: {change_positions}")
print(
    "Jednostavan S-prelaz:",
    "DA" if sign_changes == 1 else "NE"
)
# Duzina nove kubne Bezierove krive

previous_point = bezier_trial_point(0.0)
curve_length = 0.0

for step in range(1, 1001):
    t = step / 1000.0
    current_point = bezier_trial_point(t)

    curve_length += math.dist(
        previous_point,
        current_point
    )

    previous_point = current_point

chord_length = math.dist(P0, P3)

print("\nNOVA KUBNA KRIVA - DUZINA")
print(f"Duzina krive: {curve_length:.6f} m")
print(f"Duzina tetive: {chord_length:.6f} m")
print(f"Razlika: {curve_length - chord_length:.6f} m")
'@ | python -
