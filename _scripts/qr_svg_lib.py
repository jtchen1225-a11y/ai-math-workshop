"""
Pure-JS Inline SVG QR Code Generator (ISO/IEC 18004 Byte Mode, ECC Level L, Versions 1-6).
Zero external network requests, zero CDN dependencies — renders crisp vector <svg> QR codes offline.
"""

QR_SVG_JS = r"""
var QRGen = (function() {
  // Versions 1..6, ECC Level L: [size, totalDataCodewords, ecCodewordsPerBlock, numBlocks, alignCenters]
  var VERSIONS = [
    null,
    [21, 19, 7, 1, []],
    [25, 34, 10, 1, [6, 18]],
    [29, 55, 15, 1, [6, 22]],
    [33, 80, 20, 1, [6, 26]],
    [37, 108, 26, 1, [6, 30]],
    [41, 136, 18, 2, [6, 34]]
  ];

  var EXP = new Array(512);
  var LOG = new Array(256);
  (function initGF() {
    var x = 1;
    for (var i = 0; i < 255; i++) {
      EXP[i] = x;
      LOG[x] = i;
      x <<= 1;
      if (x & 256) x ^= 0x11d;
    }
    for (var j = 255; j < 512; j++) EXP[j] = EXP[j - 255];
  })();

  function gfMul(a, b) {
    if (a === 0 || b === 0) return 0;
    return EXP[LOG[a] + LOG[b]];
  }

  function rsGeneratorPoly(degree) {
    var poly = [1];
    for (var i = 0; i < degree; i++) {
      var next = new Array(poly.length + 1).fill(0);
      var root = EXP[i];
      for (var j = 0; j < poly.length; j++) {
        next[j] ^= poly[j];
        next[j + 1] ^= gfMul(poly[j], root);
      }
      poly = next;
    }
    return poly;
  }

  function rsEncode(data, ecLen) {
    var gen = rsGeneratorPoly(ecLen);
    var rem = new Array(ecLen).fill(0);
    for (var i = 0; i < data.length; i++) {
      var factor = data[i] ^ rem[0];
      rem.shift();
      rem.push(0);
      if (factor !== 0) {
        for (var j = 0; j < ecLen; j++) {
          rem[j] ^= gfMul(gen[j + 1], factor);
        }
      }
    }
    return rem;
  }

  function utf8Bytes(str) {
    var arr = Array.from(new TextEncoder().encode(str));
    return arr;
  }

  function pickVersion(byteLen) {
    for (var v = 1; v <= 6; v++) {
      var cap = VERSIONS[v][1] - 2; // 4-bit mode + 8-bit count + 4-bit terminator fits in 2 bytes
      if (byteLen <= cap) return v;
    }
    return 6;
  }

  function buildCodewords(bytes, v) {
    var totalData = VERSIONS[v][1];
    var ecLen = VERSIONS[v][2];
    var blocks = VERSIONS[v][3];
    var bits = [];
    function pushBits(val, len) {
      for (var i = len - 1; i >= 0; i--) bits.push((val >> i) & 1);
    }
    pushBits(4, 4); // Byte mode 0100
    pushBits(bytes.length, 8);
    for (var i = 0; i < bytes.length; i++) pushBits(bytes[i], 8);
    var maxBits = totalData * 8;
    var term = Math.min(4, maxBits - bits.length);
    pushBits(0, term);
    while (bits.length % 8 !== 0) bits.push(0);

    var dataCw = [];
    for (var b = 0; b < bits.length; b += 8) {
      var byte = 0;
      for (var k = 0; k < 8; k++) byte = (byte << 1) | bits[b + k];
      dataCw.push(byte);
    }
    var pads = [0xEC, 0x11];
    var pi = 0;
    while (dataCw.length < totalData) {
      dataCw.push(pads[pi % 2]);
      pi++;
    }

    if (blocks === 1) {
      return dataCw.concat(rsEncode(dataCw, ecLen));
    }
    var bLen = totalData / blocks;
    var dBlocks = [], eBlocks = [];
    for (var bi = 0; bi < blocks; bi++) {
      var slice = dataCw.slice(bi * bLen, (bi + 1) * bLen);
      dBlocks.push(slice);
      eBlocks.push(rsEncode(slice, ecLen));
    }
    var out = [];
    for (var c = 0; c < bLen; c++) {
      for (var bi2 = 0; bi2 < blocks; bi2++) out.push(dBlocks[bi2][c]);
    }
    for (var e = 0; e < ecLen; e++) {
      for (var bi3 = 0; bi3 < blocks; bi3++) out.push(eBlocks[bi3][e]);
    }
    return out;
  }

  function formatBits(eccLevelBits, mask) {
    var data = (eccLevelBits << 3) | mask;
    var rem = data << 10;
    for (var i = 14; i >= 10; i--) {
      if ((rem >> i) & 1) rem ^= (0x537 << (i - 10));
    }
    return ((data << 10) | rem) ^ 0x5412;
  }

  function makeMatrix(v, codewords) {
    var size = VERSIONS[v][0];
    var aligns = VERSIONS[v][4];
    var mat = Array.from({ length: size }, function() { return new Array(size).fill(null); });
    var isFunc = Array.from({ length: size }, function() { return new Array(size).fill(false); });

    function setFunc(r, c, val) {
      if (r < 0 || r >= size || c < 0 || c >= size) return;
      mat[r][c] = val ? 1 : 0;
      isFunc[r][c] = true;
    }

    function placeFinder(r0, c0) {
      for (var dr = -1; dr <= 7; dr++) {
        for (var dc = -1; dc <= 7; dc++) {
          var r = r0 + dr, c = c0 + dc;
          if (r < 0 || r >= size || c < 0 || c >= size) continue;
          var onBorder = (dr >= 0 && dr <= 6 && (dc === 0 || dc === 6)) ||
                         (dc >= 0 && dc <= 6 && (dr === 0 || dr === 6));
          var onCenter = (dr >= 2 && dr <= 4 && dc >= 2 && dc <= 4);
          setFunc(r, c, onBorder || onCenter);
        }
      }
    }

    placeFinder(0, 0);
    placeFinder(0, size - 7);
    placeFinder(size - 7, 0);

    // Timing patterns
    for (var i = 8; i < size - 8; i++) {
      setFunc(6, i, i % 2 === 0);
      setFunc(i, 6, i % 2 === 0);
    }

    // Alignment patterns
    for (var ai = 0; ai < aligns.length; ai++) {
      for (var aj = 0; aj < aligns.length; aj++) {
        var ar = aligns[ai], ac = aligns[aj];
        if (isFunc[ar][ac]) continue;
        for (var dr2 = -2; dr2 <= 2; dr2++) {
          for (var dc2 = -2; dc2 <= 2; dc2++) {
            var d = Math.max(Math.abs(dr2), Math.abs(dc2));
            setFunc(ar + dr2, ac + dc2, d === 2 || d === 0);
          }
        }
      }
    }

    // Dark module & reserve format info areas
    setFunc(4 * v + 9, 8, true);
    for (var f = 0; f < 9; f++) {
      if (!isFunc[8][f]) setFunc(8, f, false);
      if (!isFunc[f][8]) setFunc(f, 8, false);
    }
    for (var f2 = 0; f2 < 8; f2++) {
      setFunc(8, size - 1 - f2, false);
      setFunc(size - 1 - f2, 8, false);
    }

    // Place data bits (upward/downward 2-col zigzag)
    var bitIdx = 0;
    var totalBits = codewords.length * 8;
    var upward = true;
    for (var right = size - 1; right >= 1; right -= 2) {
      if (right === 6) right = 5;
      for (var vert = 0; vert < size; vert++) {
        var r = upward ? (size - 1 - vert) : vert;
        for (var j = 0; j < 2; j++) {
          var c = right - j;
          if (!isFunc[r][c]) {
            var dark = 0;
            if (bitIdx < totalBits) {
              dark = (codewords[bitIdx >> 3] >> (7 - (bitIdx & 7))) & 1;
              bitIdx++;
            }
            // Apply mask 0: (r + c) % 2 === 0
            if ((r + c) % 2 === 0) dark ^= 1;
            mat[r][c] = dark;
          }
        }
      }
      upward = !upward;
    }

    // Write Format Info for Level L (01) + Mask 0 (000): bit 14 is MSB, bit 0 is LSB (ISO/IEC 18004 Fig 25)
    var fmt = formatBits(1, 0);
    var topCols = [0, 1, 2, 3, 4, 5, 7, 8];
    for (var i1 = 0; i1 < 8; i1++) {
      setFunc(8, topCols[i1], (fmt >> (14 - i1)) & 1);
    }
    var leftRows = [7, 5, 4, 3, 2, 1, 0];
    for (var i2 = 0; i2 < 7; i2++) {
      setFunc(leftRows[i2], 8, (fmt >> (6 - i2)) & 1);
    }
    // Bottom-left vertical: bit 14 at (size-1, 8) up to bit 8 at (size-7, 8)
    for (var i3 = 0; i3 < 7; i3++) {
      setFunc(size - 1 - i3, 8, (fmt >> (14 - i3)) & 1);
    }
    setFunc(size - 8, 8, true); // Dark module
    // Top-right horizontal: bit 7 at (8, size-8) right to bit 0 at (8, size-1)
    for (var i4 = 0; i4 < 8; i4++) {
      setFunc(8, size - 8 + i4, (fmt >> (7 - i4)) & 1);
    }

    return mat;
  }

  function toSVG(text, pxSize) {
    var bytes = utf8Bytes(text);
    if (bytes.length > 134) bytes = bytes.slice(0, 134);
    var v = pickVersion(bytes.length);
    var cw = buildCodewords(bytes, v);
    var mat = makeMatrix(v, cw);
    var n = mat.length;
    var quiet = 3;
    var dim = n + quiet * 2;
    var w = pxSize || 240;
    var paths = [];
    for (var r = 0; r < n; r++) {
      for (var c = 0; c < n; c++) {
        if (mat[r][c]) {
          paths.push('M' + (c + quiet) + ',' + (r + quiet) + 'h1v1h-1z');
        }
      }
    }
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + dim + ' ' + dim + '" width="' + w + '" height="' + w + '" shape-rendering="crispEdges" style="background:#FFFFFF;border-radius:10px;border:1px solid #CBD8DE;display:block;margin:0 auto;">' +
      '<rect width="100%" height="100%" fill="#FFFFFF"/>' +
      '<path d="' + paths.join('') + '" fill="#102533"/>' +
      '</svg>';
  }

  return { toSVG: toSVG };
})();
"""
