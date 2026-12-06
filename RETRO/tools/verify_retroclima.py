"""Independent check of every Retro Clima .hwt.

Opens the ZIP, parses the container and the layout protobuf, and verifies the
83 resources, the 4 elements, the screen/version in description.xml and the
preview files.  It does not need the renderer.

    python verify_retroclima.py ..\\ESFERAS
"""
import argparse
import struct
import sys
import zipfile
from pathlib import Path

import hwtpack as H


def varint(b, i):
    shift = value = 0
    while True:
        x = b[i]
        i += 1
        value |= (x & 0x7F) << shift
        if not x & 0x80:
            return value, i
        shift += 7


def fields(b):
    out, i = [], 0
    while i < len(b):
        key, i = varint(b, i)
        number, wire = key >> 3, key & 7
        if wire == 0:
            value, i = varint(b, i)
            out.append((number, value))
        elif wire == 2:
            size, i = varint(b, i)
            out.append((number, b[i:i + size]))
            i += size
        elif wire == 5:
            out.append((number, struct.unpack_from("<I", b, i)[0]))
            i += 4
        elif wire == 1:
            out.append((number, struct.unpack_from("<Q", b, i)[0]))
            i += 8
        else:
            raise ValueError("wire type %d" % wire)
    return out


def first(fs, number, default=None):
    for n, v in fs:
        if n == number:
            return v
    return default


def check(path, version):
    with zipfile.ZipFile(path) as z:
        names = set(z.namelist())
        assert "com.huawei.watchface" in names, "missing watchface"
        assert "description.xml" in names, "missing description"
        assert "preview/cover.jpg" in names, "missing cover"
        assert "preview/icon_small.jpg" in names, "missing icon"
        desc = z.read("description.xml").decode("utf-8")
        blob = z.read("com.huawei.watchface")

    assert "<screen>HWHD07</screen>" in desc
    assert "<version>%s</version>" % version in desc
    assert "<title>Retro Clima " in desc
    assert "Band 6-10" in desc or "Band 6-10" in desc
    assert "NO Band 11" in desc

    ver, zero, prolen, fatlen, pad, bodylen, tail = struct.unpack(
        "<BBHHHII", blob[:16])
    assert (ver, zero, pad, tail) == (2, 0, 0, 0), "header flags"
    assert 16 + prolen + fatlen + bodylen == len(blob), "length"
    assert blob[16 + prolen + fatlen:16 + prolen + fatlen + 8] == H.RES_PREFIX

    proto = blob[16:16 + prolen]
    elements = [v for n, v in fields(proto) if n == 1]
    assert len(elements) == 4, "4 elements"
    labels = [first(fields(e), 1) for e in elements]
    assert labels == [0, 1, 2, 3], "element labels %r" % labels

    weather = None
    for e in elements:
        for n, v in fields(e):
            if n == 5:
                layer = fields(v)
                if first(layer, 2) == 2:
                    body = fields(first(layer, 5))
                    if first(body, 3) == H.VALUE_WEATHER:
                        weather = [x for m, x in body if m == 1]
    assert weather and len(weather) == 11, "weather map"
    assert weather[2] != weather[0], "night and day must differ"
    for name in weather:
        assert name.isdigit() and 4 <= int(name) <= 10, "weather resource"

    count = fatlen // 8
    assert count == 83, "83 resources"
    body = blob[16 + prolen + fatlen:]
    used = 8
    sizes = []
    for i in range(count):
        off, size = struct.unpack_from("<II", blob, 16 + prolen + i * 8)
        assert off == used, "fat offset %d" % i
        used += size
        block = body[off:off + size]
        assert block[:4] == H.IMG_MARK, "image marker %d" % i
        w, h = struct.unpack_from("<HH", block, 4)
        assert H.decode_pixels(block) == w * h, "pixels %d" % i
        sizes.append((w, h))
    assert used == bodylen
    assert sizes[0] == (126, 238), "thumbnail size"
    assert sizes[2] == (194, 368), "background size"

    title = desc.split("<title>", 1)[1].split("</title>", 1)[0]
    return title, count, len(blob), len(sizes)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder", nargs="?", default="../ESFERAS")
    ap.add_argument("--version", default="2.1.0")
    args = ap.parse_args()
    root = Path(args.folder)
    if not root.is_absolute():
        root = Path(__file__).resolve().parent / root
    files = sorted(root.glob("*/*.hwt"))
    if not files:
        raise SystemExit("no .hwt files in %s" % root)
    print("version", args.version)
    for p in files:
        title, count, size, _ = check(p, args.version)
        print("%-12s %-22s resources=%d hwt=%dB" % (
            p.parent.name, title, count, size))
    print("OK", len(files), "faces")


if __name__ == "__main__":
    sys.exit(main())
