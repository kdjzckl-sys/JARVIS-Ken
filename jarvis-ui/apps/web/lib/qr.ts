/**
 * Minimal, dependency-free QR Code generator (byte mode, ECC level M).
 *
 * Adapted from Nayuki's "QR Code generator" reference implementation (MIT).
 * Trimmed to the byte-mode encode path we need: take a URL string, return a
 * boolean matrix, render it as an inline SVG string. No canvas, no network, no
 * npm dependency — so the publish-handoff QR works offline in the cockpit.
 *
 * https://www.nayuki.io/page/qr-code-generator-library  (MIT License)
 */

// --- Reed-Solomon over GF(256), generator 0x11D --------------------------------

function gfMul(x: number, y: number): number {
  let z = 0;
  for (let i = 7; i >= 0; i--) {
    z = (z << 1) ^ ((z >>> 7) * 0x11d);
    z ^= ((y >>> i) & 1) * x;
  }
  return z & 0xff;
}

function rsComputeDivisor(degree: number): number[] {
  const result = new Array<number>(degree).fill(0);
  result[degree - 1] = 1;
  let root = 1;
  for (let i = 0; i < degree; i++) {
    for (let j = 0; j < result.length; j++) {
      result[j] = gfMul(result[j], root);
      if (j + 1 < result.length) result[j] ^= result[j + 1];
    }
    root = gfMul(root, 0x02);
  }
  return result;
}

function rsComputeRemainder(data: number[], divisor: number[]): number[] {
  const result = new Array<number>(divisor.length).fill(0);
  for (const b of data) {
    const factor = b ^ result.shift()!;
    result.push(0);
    for (let i = 0; i < divisor.length; i++) result[i] ^= gfMul(divisor[i], factor);
  }
  return result;
}

// --- ECC level M tables (versions 1..40) ---------------------------------------
// Error-correction codewords per block, and number of blocks, for level M.

const ECC_CODEWORDS_PER_BLOCK_M = [
  -1, 10, 16, 26, 18, 24, 16, 18, 22, 22, 26, 30, 22, 22, 24, 24, 28, 28, 26, 26, 26, 26, 28, 28,
  28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28,
];
const NUM_ECC_BLOCKS_M = [
  -1, 1, 1, 1, 2, 2, 4, 4, 4, 5, 5, 5, 8, 9, 9, 10, 10, 11, 13, 14, 16, 17, 17, 18, 20, 21, 23, 25,
  26, 28, 29, 31, 33, 35, 37, 38, 40, 43, 45, 47, 49,
];

const ECC_FORMAT_BITS_M = 0; // level M format indicator

// --- core ----------------------------------------------------------------------

function getNumRawDataModules(ver: number): number {
  let result = (16 * ver + 128) * ver + 64;
  if (ver >= 2) {
    const numAlign = Math.floor(ver / 7) + 2;
    result -= (25 * numAlign - 10) * numAlign - 55;
    if (ver >= 7) result -= 36;
  }
  return result;
}

function getNumDataCodewords(ver: number): number {
  return (
    Math.floor(getNumRawDataModules(ver) / 8) -
    ECC_CODEWORDS_PER_BLOCK_M[ver] * NUM_ECC_BLOCKS_M[ver]
  );
}

/** Smallest version (1..40) at level M that fits `byteLen` bytes in byte mode. */
function chooseVersion(byteLen: number): number {
  for (let ver = 1; ver <= 40; ver++) {
    const dataCapacityBits = getNumDataCodewords(ver) * 8;
    const charCountBits = ver <= 9 ? 8 : 16;
    const usedBits = 4 + charCountBits + byteLen * 8;
    if (usedBits <= dataCapacityBits) return ver;
  }
  throw new Error("Data too long for QR (byte mode, level M)");
}

function getAlignmentPositions(ver: number): number[] {
  if (ver === 1) return [];
  const numAlign = Math.floor(ver / 7) + 2;
  const step = Math.floor((ver * 4 + numAlign * 2 + 1) / (numAlign * 2 - 2)) * 2;
  const result: number[] = [6];
  for (let pos = ver * 4 + 10; result.length < numAlign; pos -= step) result.splice(1, 0, pos);
  return result;
}

type Grid = boolean[][];

/** Build the full module matrix for `text` (UTF-8 byte mode, level M). */
export function qrMatrix(text: string): Grid {
  const bytes = Array.from(new TextEncoder().encode(text));
  const ver = chooseVersion(bytes.length);
  const size = ver * 4 + 17;

  // --- bitstream: mode(0100) + char count + data ---
  const bits: number[] = [];
  const appendBits = (val: number, len: number) => {
    for (let i = len - 1; i >= 0; i--) bits.push((val >>> i) & 1);
  };
  appendBits(0b0100, 4); // byte mode
  appendBits(bytes.length, ver <= 9 ? 8 : 16);
  for (const b of bytes) appendBits(b, 8);

  const dataCapacityBits = getNumDataCodewords(ver) * 8;
  appendBits(0, Math.min(4, dataCapacityBits - bits.length)); // terminator
  while (bits.length % 8 !== 0) bits.push(0); // byte align
  for (let pad = 0xec; bits.length < dataCapacityBits; pad ^= 0xec ^ 0x11) appendBits(pad, 8);

  // pack to codewords
  const dataCodewords: number[] = [];
  for (let i = 0; i < bits.length; i += 8) {
    let b = 0;
    for (let j = 0; j < 8; j++) b = (b << 1) | bits[i + j];
    dataCodewords.push(b);
  }

  // --- ECC + interleave ---
  const numBlocks = NUM_ECC_BLOCKS_M[ver];
  const eccLen = ECC_CODEWORDS_PER_BLOCK_M[ver];
  const rawCodewords = Math.floor(getNumRawDataModules(ver) / 8);
  const numShortBlocks = numBlocks - (rawCodewords % numBlocks);
  const shortBlockLen = Math.floor(rawCodewords / numBlocks);

  const blocks: number[][] = [];
  const divisor = rsComputeDivisor(eccLen);
  let k = 0;
  for (let i = 0; i < numBlocks; i++) {
    const datLen = shortBlockLen - eccLen + (i < numShortBlocks ? 0 : 1);
    const dat = dataCodewords.slice(k, k + datLen);
    k += datLen;
    const ecc = rsComputeRemainder(dat, divisor);
    if (i < numShortBlocks) dat.push(0); // pad short blocks for interleave alignment
    blocks.push(dat.concat(ecc));
  }

  const finalCodewords: number[] = [];
  for (let i = 0; i < blocks[0].length; i++) {
    for (let j = 0; j < blocks.length; j++) {
      // skip the padding cell of short blocks in the data region
      if (i !== shortBlockLen - eccLen || j >= numShortBlocks) finalCodewords.push(blocks[j][i]);
    }
  }

  // --- module grid + function-pattern reservation ---
  const modules: Grid = Array.from({ length: size }, () => new Array<boolean>(size).fill(false));
  const isFunction: boolean[][] = Array.from({ length: size }, () => new Array<boolean>(size).fill(false));

  const setFn = (x: number, y: number, dark: boolean) => {
    if (x < 0 || y < 0 || x >= size || y >= size) return;
    modules[y][x] = dark;
    isFunction[y][x] = true;
  };

  // finder + separators
  const drawFinder = (cx: number, cy: number) => {
    for (let dy = -4; dy <= 4; dy++) {
      for (let dx = -4; dx <= 4; dx++) {
        const dist = Math.max(Math.abs(dx), Math.abs(dy));
        const x = cx + dx;
        const y = cy + dy;
        if (x >= 0 && x < size && y >= 0 && y < size) setFn(x, y, dist !== 2 && dist !== 4);
      }
    }
  };
  drawFinder(3, 3);
  drawFinder(size - 4, 3);
  drawFinder(3, size - 4);

  // timing patterns
  for (let i = 0; i < size; i++) {
    setFn(6, i, i % 2 === 0);
    setFn(i, 6, i % 2 === 0);
  }

  // alignment patterns
  const aligns = getAlignmentPositions(ver);
  for (const ay of aligns) {
    for (const ax of aligns) {
      const onFinder =
        (ax === 6 && ay === 6) ||
        (ax === 6 && ay === size - 7) ||
        (ax === size - 7 && ay === 6);
      if (onFinder) continue;
      for (let dy = -2; dy <= 2; dy++) {
        for (let dx = -2; dx <= 2; dx++) {
          setFn(ax + dx, ay + dy, Math.max(Math.abs(dx), Math.abs(dy)) !== 1);
        }
      }
    }
  }

  // reserve format-info cells (filled after masking). Skip i===6: those two
  // cells (8,6) and (6,8) belong to the timing patterns, not the format strip.
  for (let i = 0; i < 9; i++) {
    if (i === 6) continue;
    setFn(8, i, false);
    setFn(i, 8, false);
  }
  for (let i = 0; i < 8; i++) {
    setFn(size - 1 - i, 8, false);
    setFn(8, size - 1 - i, false);
  }
  setFn(8, size - 8, true); // dark module

  // version info (ver >= 7) — a function pattern, drawn before masking
  if (ver >= 7) {
    let rem = ver;
    for (let i = 0; i < 12; i++) rem = (rem << 1) ^ ((rem >>> 11) * 0x1f25);
    const vbits = (ver << 12) | rem;
    for (let i = 0; i < 18; i++) {
      const bit = ((vbits >>> i) & 1) !== 0;
      const a = size - 11 + (i % 3);
      const b = Math.floor(i / 3);
      setFn(a, b, bit);
      setFn(b, a, bit);
    }
  }

  // --- place data with zigzag ---
  let bitIdx = 0;
  const totalDataBits = finalCodewords.length * 8;
  for (let right = size - 1; right >= 1; right -= 2) {
    const col = right === 6 ? 5 : right; // skip the vertical timing column
    for (let vert = 0; vert < size; vert++) {
      for (let j = 0; j < 2; j++) {
        const x = col - j;
        const upward = ((right + 1) & 2) === 0;
        const y = upward ? size - 1 - vert : vert;
        if (!isFunction[y][x] && bitIdx < totalDataBits) {
          const dark = ((finalCodewords[bitIdx >>> 3] >>> (7 - (bitIdx & 7))) & 1) !== 0;
          modules[y][x] = dark;
          bitIdx++;
        }
      }
    }
  }

  // --- masking: evaluate all 8, keep lowest penalty ---
  const applyMask = (grid: Grid, mask: number, on: boolean) => {
    for (let y = 0; y < size; y++) {
      for (let x = 0; x < size; x++) {
        if (isFunction[y][x]) continue;
        let invert = false;
        switch (mask) {
          case 0: invert = (x + y) % 2 === 0; break;
          case 1: invert = y % 2 === 0; break;
          case 2: invert = x % 3 === 0; break;
          case 3: invert = (x + y) % 3 === 0; break;
          case 4: invert = (Math.floor(x / 3) + Math.floor(y / 2)) % 2 === 0; break;
          case 5: invert = ((x * y) % 2) + ((x * y) % 3) === 0; break;
          case 6: invert = (((x * y) % 2) + ((x * y) % 3)) % 2 === 0; break;
          case 7: invert = (((x + y) % 2) + ((x * y) % 3)) % 2 === 0; break;
        }
        if (invert && on) grid[y][x] = !grid[y][x];
      }
    }
  };

  const drawFormatBits = (grid: Grid, mask: number) => {
    const data = (ECC_FORMAT_BITS_M << 3) | mask;
    let rem = data;
    for (let i = 0; i < 10; i++) rem = (rem << 1) ^ ((rem >>> 9) * 0x537);
    const formatBits = ((data << 10) | rem) ^ 0x5412;
    const getBit = (i: number) => ((formatBits >>> i) & 1) !== 0;
    for (let i = 0; i <= 5; i++) grid[i][8] = getBit(i);
    grid[7][8] = getBit(6);
    grid[8][8] = getBit(7);
    grid[8][7] = getBit(8);
    for (let i = 9; i < 15; i++) grid[8][14 - i] = getBit(i);
    for (let i = 0; i < 8; i++) grid[8][size - 1 - i] = getBit(i);
    for (let i = 8; i < 15; i++) grid[size - 15 + i][8] = getBit(i);
    grid[size - 8][8] = true; // dark module
  };

  const penalty = (grid: Grid): number => {
    let score = 0;
    // rule 1: runs of 5+ same color in rows/cols
    for (let y = 0; y < size; y++) {
      let runColor = grid[y][0];
      let runLen = 1;
      for (let x = 1; x < size; x++) {
        if (grid[y][x] === runColor) {
          runLen++;
          if (runLen === 5) score += 3;
          else if (runLen > 5) score++;
        } else {
          runColor = grid[y][x];
          runLen = 1;
        }
      }
    }
    for (let x = 0; x < size; x++) {
      let runColor = grid[0][x];
      let runLen = 1;
      for (let y = 1; y < size; y++) {
        if (grid[y][x] === runColor) {
          runLen++;
          if (runLen === 5) score += 3;
          else if (runLen > 5) score++;
        } else {
          runColor = grid[y][x];
          runLen = 1;
        }
      }
    }
    // rule 2: 2x2 blocks
    for (let y = 0; y < size - 1; y++) {
      for (let x = 0; x < size - 1; x++) {
        const c = grid[y][x];
        if (c === grid[y][x + 1] && c === grid[y + 1][x] && c === grid[y + 1][x + 1]) score += 3;
      }
    }
    // rule 4: dark/light balance
    let dark = 0;
    for (let y = 0; y < size; y++) for (let x = 0; x < size; x++) if (grid[y][x]) dark++;
    const total = size * size;
    const k2 = Math.floor((Math.abs(dark * 20 - total * 10) + total - 1) / total) - 1;
    score += k2 * 10;
    return score;
  };

  let bestMask = 0;
  let bestScore = Infinity;
  for (let mask = 0; mask < 8; mask++) {
    applyMask(modules, mask, true);
    drawFormatBits(modules, mask);
    const score = penalty(modules);
    if (score < bestScore) {
      bestScore = score;
      bestMask = mask;
    }
    applyMask(modules, mask, true); // undo (XOR is its own inverse)
  }
  applyMask(modules, bestMask, true);
  drawFormatBits(modules, bestMask);

  return modules;
}

/**
 * Render a QR for `text` as an inline SVG string (no external request, no
 * <img>). `size` is the rendered pixel box; `quietZone` is the light margin in
 * modules (4 is the spec minimum for reliable scanning).
 */
export function qrSvg(
  text: string,
  opts: { size?: number; quietZone?: number; dark?: string; light?: string } = {},
): string {
  const { size = 180, quietZone = 4, dark = "#0a0a0d", light = "#ffffff" } = opts;
  const matrix = qrMatrix(text);
  const n = matrix.length;
  const dim = n + quietZone * 2;

  let rects = "";
  for (let y = 0; y < n; y++) {
    for (let x = 0; x < n; x++) {
      if (matrix[y][x]) rects += `M${x + quietZone},${y + quietZone}h1v1h-1z`;
    }
  }

  return [
    `<svg xmlns="http://www.w3.org/2000/svg" width="${size}" height="${size}" viewBox="0 0 ${dim} ${dim}" shape-rendering="crispEdges" role="img" aria-label="QR code">`,
    `<rect width="${dim}" height="${dim}" fill="${light}"/>`,
    `<path d="${rects}" fill="${dark}"/>`,
    `</svg>`,
  ].join("");
}
