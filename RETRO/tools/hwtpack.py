"""Minimal writer for legacy Huawei/Honor .hwt faces (HWHD07, 194x368).

The container is the one used by every Band 6 face in the community:

    com.huawei.watchface = <header><layout protobuf><FAT><body>
    header  = "<BBHHHII" version 2, flags 0, proto len, fat len, 0, body len, 0
    body    = "UUUU\\x01\\x00\\x00\\x01" + image blocks
    block   = "45 23 88 88" + u16 w + u16 h + BGRA / RLE stream

No third-party code, no dependencies beyond Pillow.  Kept here so the whole
Retro Clima folder can be copied and rebuilt on its own.
"""
import struct

from PIL import Image

RES_PREFIX = bytes([0x55, 0x55, 0x55, 0x55, 0x01, 0x00, 0x00, 0x01])
IMG_MARK = bytes([0x45, 0x23, 0x88, 0x88])
RLE_MAGIC = bytes([0x89, 0x67, 0x45, 0x23])

DRAW_SINGLE, DRAW_SELECTED, DRAW_COMBINED = 1, 2, 3
VALUE_STEPS, VALUE_BATTERY = 0, 9
VALUE_DAY_TENS, VALUE_DAY_UNITS, VALUE_MONTH = 70, 71, 51
VALUE_WEEKDAY, VALUE_WEATHER = 52, 53


# ----------------------------------------------------------------- protobuf
def varint(n):
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        out.append(b | 0x80 if n else b)
        if not n:
            return bytes(out)


def fv(field, value):
    return varint(field << 3) + varint(value)


def fb(field, value):
    if isinstance(value, str):
        value = value.encode()
    return varint((field << 3) | 2) + varint(len(value)) + value


def point(x, y):
    return fv(1, x) + fv(2, y)


def rect(x, y, w, h):
    return fv(1, x) + fv(2, y) + fv(3, w) + fv(4, h)


# -------------------------------------------------------------------- layers
def layer_single(index, name, x, y):
    return fv(1, index) + fv(2, DRAW_SINGLE) + fb(4, fb(1, name) + fb(2, point(x, y)))


def layer_selected(index, value_type, names, x, y):
    body = (b"".join(fb(1, n) for n in names) + fb(2, point(x, y))
            + fv(3, value_type))
    return fv(1, index) + fv(2, DRAW_SELECTED) + fb(5, body)


def layer_combined(index, value_type, names, default_name, x, y, align=2):
    body = (b"".join(fb(1, n) for n in names)
            + fb(2, default_name) + fb(2, default_name)
            + fb(3, point(x, y)) + fv(4, align) + fv(5, value_type))
    return fv(1, index) + fv(2, DRAW_COMBINED) + fb(6, body)


def container(index, data_type, layers):
    return (fv(1, index) + fv(2, 0)
            + b"".join(fb(6, lay) for lay in layers)
            + fb(7, b"") + fv(8, data_type))


def element(label, layers=None, containers=None):
    out = fv(1, label) + fv(2, 0)
    out += b"".join(fb(5, lay) for lay in (layers or []))
    out += b"".join(fb(8, c) for c in (containers or []))
    return out


def layer_text(index, value_type, fill, rect_xywh, align=1, font=7, size=4,
               alpha=255):
    """Native text layer (temperature).  Field map matches the stock faces."""
    def color(c):
        if len(c) == 3:
            c = tuple(c) + (255,)
        return fv(1, c[0]) + fv(2, c[1]) + fv(3, c[2]) + fv(4, c[3])

    style = (fb(1, color((0, 0, 0, 0))) + fb(2, color(fill))
             + fv(3, value_type) + fv(4, align) + fv(5, font) + fv(6, size)
             + fv(7, alpha) + fb(8, rect(*rect_xywh)))
    return fv(1, index) + fv(2, 10) + fb(11, style)


# -------------------------------------------------------------------- images
def encode_image(im):
    im = im.convert("RGBA")
    raw = im.tobytes()
    px = [bytes((raw[i + 2], raw[i + 1], raw[i], raw[i + 3]))
          for i in range(0, len(raw), 4)]
    assert not any(p == RLE_MAGIC for p in px), "magic-valued pixel in image"
    out = bytearray(IMG_MARK + struct.pack("<HH", im.width, im.height))
    i = 0
    while i < len(px):
        p = px[i]
        j = i + 1
        while j < len(px) and px[j] == p:
            j += 1
        n = j - i
        if n > 3:
            out += RLE_MAGIC + p + struct.pack("<I", n)
        else:
            out += p * n
        i = j
    return bytes(out)


def pack_resources(images):
    blobs = [encode_image(im) for im in images]
    fat = bytearray()
    offset = len(RES_PREFIX)
    for b in blobs:
        fat += struct.pack("<II", offset, len(b))
        offset += len(b)
    return bytes(fat), RES_PREFIX + b"".join(blobs)


def assemble(proto, fat, body):
    header = struct.pack("<BBHHHII", 2, 0, len(proto), len(fat), 0, len(body), 0)
    return header + proto + fat + body


def decode_pixels(blk):
    w, h = struct.unpack_from("<HH", blk, 4)
    i, count = 8, 0
    while count < w * h:
        if blk[i:i + 4] == RLE_MAGIC:
            i += 8
            run = struct.unpack_from("<I", blk, i)[0]
            i += 4
            count += run
        else:
            i += 4
            count += 1
    assert i == len(blk), "trailing bytes in block"
    return count


def selftest(blob, images):
    ver, zero, prolen, fatlen, pad, bodylen, tail = struct.unpack("<BBHHHII", blob[:16])
    assert (ver, zero, pad, tail) == (2, 0, 0, 0), "header flags"
    assert 16 + prolen + fatlen + bodylen == len(blob), "length mismatch"
    assert blob[16 + prolen + fatlen:16 + prolen + fatlen + 8] == RES_PREFIX, "body marker"
    n = fatlen // 8
    assert n == len(images), "fat count %d != images %d" % (n, len(images))
    body = blob[16 + prolen + fatlen:]
    used = 8
    for i in range(n):
        off, size = struct.unpack_from("<II", blob, 16 + prolen + i * 8)
        assert off == used, "fat %d offset" % i
        used += size
        blk = body[off:off + size]
        assert blk[:4] == IMG_MARK, "block %d marker" % i
        w, h = struct.unpack_from("<HH", blk, 4)
        assert (w, h) == images[i].size, "block %d size" % i
        assert decode_pixels(blk) == w * h, "block %d pixels" % i
    assert used == bodylen, "body length"
    assert images[0].size == (126, 238), "resource 001 must be 126x238"
    assert b"001" not in blob[16:16 + prolen], "layout must not reference 001"
    return n
