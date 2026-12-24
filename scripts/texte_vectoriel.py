"""Texte → chemins SVG (HarfBuzz + fontTools) et amincissement géométrique de contours (shapely)."""
import io
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen


class Font:
    def __init__(self, path):
        self.tt = TTFont(path)
        self.gs = self.tt.getGlyphSet()
        self.order = self.tt.getGlyphOrder()
        self.hbfont = hb.Font(hb.Face(hb.Blob.from_file_path(path)))
        self.upem = self.tt["head"].unitsPerEm

    def shape(self, text, features=None):
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(self.hbfont, buf, features or {})
        return buf.glyph_infos, buf.glyph_positions

    def draw(self, pen, text, x, y, size, spacing=0.0, sx=1.0, features=None):
        infos, pos = self.shape(text, features)
        s = size / self.upem
        cx = 0.0
        for i, p in zip(infos, pos):
            g = self.order[i.codepoint]
            t = (s * sx, 0, 0, -s, x + (cx + p.x_offset * s) * sx, y - p.y_offset * s)
            self.gs[g].draw(TransformPen(pen, t))
            cx += p.x_advance * s + spacing
        return cx * sx

    def path(self, text, x, y, size, **kw):
        pen = SVGPathPen(self.gs)
        self.draw(pen, text, x, y, size, **kw)
        return pen.getCommands()

    def ink(self, text, size, **kw):
        """Boîte d'encre (x0, y0, x1, y1) en coordonnées SVG (y vers le bas), origine (0, 0) = ligne de base."""
        pen = BoundsPen(self.gs)
        self.draw(pen, text, 0, 0, size, **kw)
        return pen.bounds


def render(svg_body, w, h, scale=1.0):
    import cairosvg
    from PIL import Image
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w*scale}" height="{h*scale}">{svg_body}</svg>'
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert("RGBA")
from fontTools.pens.basePen import BasePen
from shapely.geometry import Polygon
from shapely.ops import unary_union


class FlatPen(BasePen):
    def __init__(self, glyphSet=None, steps=12):
        super().__init__(glyphSet); self.contours, self.cur, self.steps = [], [], steps
    def _moveTo(self, p): self.cur = [p]
    def _lineTo(self, p): self.cur.append(p)
    def _curveToOne(self, p1, p2, p3):
        p0 = self.cur[-1]
        for i in range(1, self.steps + 1):
            t = i / self.steps; u = 1 - t
            self.cur.append((u**3*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t**3*p3[0],
                             u**3*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t**3*p3[1]))
    def _qCurveToOne(self, p1, p2):
        p0 = self.cur[-1]
        for i in range(1, self.steps + 1):
            t = i / self.steps; u = 1 - t
            self.cur.append((u*u*p0[0]+2*u*t*p1[0]+t*t*p2[0], u*u*p0[1]+2*u*t*p1[1]+t*t*p2[1]))
    def _closePath(self):
        if len(self.cur) > 2: self.contours.append(self.cur)
        self.cur = []
    _endPath = _closePath


def eroded_d(contours, d):
    """contours : listes de points (déjà transformés en px). Remplissage pair-impair, puis érosion."""
    geom = None
    for c in contours:
        p = Polygon(c).buffer(0)
        geom = p if geom is None else geom.symmetric_difference(p)
    if geom is None: return ""
    geom = geom.buffer(-d, join_style=1, quad_segs=4)
    polys = [geom] if geom.geom_type == "Polygon" else list(geom.geoms)
    out = []
    for pg in polys:
        for ring in [pg.exterior, *pg.interiors]:
            pts = list(ring.coords)[:-1]
            out.append("M" + " L".join(f"{x:.2f} {y:.2f}" for x, y in pts) + "Z")
    return "".join(out)
