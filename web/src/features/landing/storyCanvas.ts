import provinces from "./provinces.json";

// Animasi cerita landing page, digerakkan scroll. Tahap k:
// 0 peta penuh, 1 peta di kanan, 2 graf topik, 3 celah ditandai, 4 jawaban bersumber.

type Point = [number, number];

interface Paper {
  x: number;
  y: number;
  hub: number;
  index: number;
  delay: number;
  size: number;
}

const MAP_WIDTH = 793;
const MAP_TOP = 15;
const FONT = ' "Plus Jakarta Sans Variable", system-ui, sans-serif';

const RED = "#D81B27";
const AMBER = "#D97706";
const EMERALD = "#059669";
const INK = "#0F172A";

const PAPER_WEIGHT: Record<string, number> = {
  "Jawa Timur": 34,
  "Jawa Barat": 32,
  "Jawa Tengah": 29,
  Yogyakarta: 14,
  "Jakarta Raya": 8,
  Banten: 9,
  "Sulawesi Selatan": 14,
  "Sumatera Utara": 13,
  "Sumatera Barat": 12,
  Aceh: 8,
  Lampung: 8,
  Bali: 6,
  "Sumatera Selatan": 8,
  "Nusa Tenggara Barat": 5,
  "Nusa Tenggara Timur": 3,
  Papua: 4,
};

// x, y: posisi di graf (0..1). home: posisi awal di peta.
const HUBS: {
  label: string;
  x: number;
  y: number;
  weight: number;
  home: Point;
}[] = [
  { label: "Stunting", x: 0.5, y: 0.45, weight: 1.5, home: [470, 276] },
  { label: "Gizi ibu", x: 0.3, y: 0.2, weight: 1, home: [282, 262] },
  { label: "Sanitasi", x: 0.76, y: 0.24, weight: 1, home: [345, 112] },
  { label: "Pola asuh", x: 0.14, y: 0.5, weight: 0.9, home: [48, 62] },
  { label: "Machine learning", x: 0.88, y: 0.58, weight: 1.05, home: [182, 188] },
  { label: "ASI eksklusif", x: 0.32, y: 0.82, weight: 0.95, home: [432, 168] },
  { label: "Data posyandu 3T", x: 0.66, y: 0.86, weight: 0.75, home: [716, 196] },
];
const LINKS = [[0, 1], [0, 2], [0, 3], [0, 4], [0, 5], [0, 6], [1, 5], [1, 3], [2, 4]];
const GAP = [4, 6];

const clamp = (v: number, min: number, max: number) =>
  Math.max(min, Math.min(max, v));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const ease = (value: number) => {
  const t = clamp(value, 0, 1);
  return t * t * (3 - 2 * t);
};

const createPapers = (): Paper[] => {
  const ctx = document.createElement("canvas").getContext("2d")!;
  // Seed tetap supaya sebaran titik selalu sama.
  let seed = 7;
  const random = () => {
    seed = (seed * 16807) % 2147483647;
    return seed / 2147483647;
  };

  const spots: Point[] = [];
  for (const [name, d] of Object.entries(provinces)) {
    const nums = d.match(/-?[\d.]+/g)!.map(Number);
    const xs = nums.filter((_, i) => i % 2 === 0);
    const ys = nums.filter((_, i) => i % 2 === 1);
    const [x0, x1] = [Math.min(...xs), Math.max(...xs)];
    const [y0, y1] = [Math.min(...ys), Math.max(...ys)];
    const path = new Path2D(d);
    let left = Math.round((PAPER_WEIGHT[name] ?? 3) * 1.7);
    for (let tries = 0; left > 0 && tries < 4000; tries++) {
      const x = mix(x0, x1, random());
      const y = mix(y0, y1, random());
      if (ctx.isPointInPath(path, x, y)) {
        spots.push([x, y]);
        left--;
      }
    }
  }

  const total = HUBS.reduce((sum, hub) => sum + hub.weight, 0);
  const counts = HUBS.map(() => 0);
  return spots.map(([x, y]) => {
    let r = random() * total;
    let hub = 0;
    while (hub < HUBS.length - 1 && r > HUBS[hub].weight) {
      r -= HUBS[hub].weight;
      hub++;
    }
    return {
      x,
      y,
      hub,
      index: counts[hub]++,
      delay: random(),
      size: 1.8 + random() * 1.6,
    };
  });
};

// Hubungkan tiap paper ke paper setopik yang terdekat.
const nearestPairs = (papers: Paper[]) => {
  const pairs: Point[] = [];
  papers.forEach((p, i) => {
    let best = -1;
    let bestDist = 90;
    papers.forEach((q, j) => {
      if (j === i || q.hub !== p.hub) return;
      const dist = Math.hypot(p.x - q.x, p.y - q.y);
      if (dist > 9 && dist < bestDist) {
        bestDist = dist;
        best = j;
      }
    });
    if (best >= 0) pairs.push([i, best]);
  });
  return pairs;
};

export const startStory = (canvas: HTMLCanvasElement, story: HTMLElement) => {
  const g = canvas.getContext("2d");
  if (!g) return () => {};

  const land = Object.values(provinces).map((d) => new Path2D(d));
  const papers = createPapers();
  const pairs = nearestPairs(papers);
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");

  const line = (...points: Point[]) => {
    g.beginPath();
    points.forEach((p) => g.lineTo(...p));
    g.stroke();
  };
  const dot = ([x, y]: Point, r: number, color: string) => {
    g.fillStyle = color;
    g.beginPath();
    g.arc(x, y, r, 0, Math.PI * 2);
    g.fill();
  };

  const draw = (k: number) => {
    const w = canvas.clientWidth;
    const h = canvas.clientHeight;
    if (!w || !h) return;
    const dpr = Math.min(2, window.devicePixelRatio || 1);
    const pw = Math.round(w * dpr);
    const ph = Math.round(h * dpr);
    if (canvas.width !== pw || canvas.height !== ph) {
      canvas.width = pw;
      canvas.height = ph;
    }
    g.setTransform(dpr, 0, 0, dpr, 0, 0);
    g.clearRect(0, 0, w, h);

    const stage = (i: number) => ease((k - i + 0.8) / 0.7);
    const toSide = stage(1);
    const toGraph = stage(2);
    const toGap = stage(3);
    const toAnswer = stage(4);

    // Tata letak: peta hero -> peta samping -> area graf.
    const small = w < 860;
    const cw = Math.min(w, 1360);
    const left = (w - cw) / 2 + 24;
    const heroW = small
      ? Math.min(w * 1.06, 1480)
      : Math.min(w * 0.97, 1480, (h - 330) * 2.75);
    const heroY = small
      ? Math.max(h * 0.62, 440)
      : Math.max(h - heroW * 0.378 - 24, h < 740 ? 440 : 0);
    const sideW = small ? w - 24 : Math.min(cw * 0.62, w - left - cw * 0.36);
    const sideX = small ? 12 : left + cw * 0.36;
    const sideY = small ? h * 0.1 : h * 0.5 - sideW * 0.19;
    const mapX = mix((w - heroW) / 2, sideX, toSide);
    const mapY = mix(heroY, sideY, toSide);
    const scale = mix(heroW, sideW, toSide) / MAP_WIDTH;
    const onMap = (x: number, y: number): Point => [
      mapX + x * scale,
      mapY + (y - MAP_TOP) * scale,
    ];
    const graph = small
      ? { x: 34, y: h * 0.05, w: w - 68, h: h * 0.3 }
      : { x: left + cw * 0.42, y: h * 0.08, w: cw * 0.55, h: h * 0.82 };
    const unit = Math.min(graph.w, graph.h) / 100;

    const hubs = HUBS.map((hub): Point => {
      const [x, y] = onMap(...hub.home);
      return [
        mix(x, graph.x + hub.x * graph.w, toGraph),
        mix(y, graph.y + hub.y * graph.h, toGraph),
      ];
    });
    const spots = papers.map((p): Point => {
      const t = ease(toGraph * 1.6 - p.delay * 0.6);
      const angle = p.index * 2.39996; // sudut emas
      const radius =
        unit * (3.8 + 1.5 * Math.sqrt(p.index + 1)) * (small ? 0.9 : 1);
      const [x, y] = onMap(p.x, p.y);
      return [
        mix(x, hubs[p.hub][0] + Math.cos(angle) * radius, t),
        mix(y, hubs[p.hub][1] + Math.sin(angle) * radius, t),
      ];
    });

    // Saat celah disorot, topik lain memudar.
    const faint = 1 - 0.72 * toGap * (1 - toAnswer);
    const visibility = (hub: number) => (GAP.includes(hub) ? 1 : faint);

    if (toGraph < 1) {
      g.save();
      g.translate(mapX, mapY - MAP_TOP * scale);
      g.scale(scale, scale);
      g.fillStyle = "#E9EEF4";
      g.globalAlpha = 1 - toGraph;
      land.forEach((path) => g.fill(path));
      g.restore();

      g.strokeStyle = RED;
      g.lineWidth = 0.8;
      g.globalAlpha = 0.24 * (1 - toGraph);
      pairs.forEach(([a, b]) => line(spots[a], spots[b]));
    }

    if (toGraph > 0) {
      g.lineWidth = 1;
      g.strokeStyle = "#94A3B8";
      g.globalAlpha = toGraph * faint;
      LINKS.forEach(([a, b]) => line(hubs[a], hubs[b]));
      g.strokeStyle = "#CBD5E1";
      papers.forEach((p, i) => {
        if (p.index % 2) return;
        g.globalAlpha = toGraph * 0.7 * visibility(p.hub);
        line(hubs[p.hub], spots[i]);
      });
    }

    papers.forEach((p, i) => {
      g.globalAlpha = mix(0.78, 0.7 * visibility(p.hub), toGraph);
      dot(spots[i], p.size * (small ? 0.75 : 1), RED);
    });

    const [gapA, gapB] = GAP.map((i) => hubs[i]);
    if (toGap > 0) {
      g.globalAlpha = toGap * (1 - toAnswer * 0.75);
      g.strokeStyle = AMBER;
      g.lineWidth = 2.5;
      g.setLineDash([7, 7]);
      line(gapA, [
        mix(gapA[0], gapB[0], toGap),
        mix(gapA[1], gapB[1], toGap),
      ]);
      g.setLineDash([]);
    }

    g.textAlign = "center";
    g.textBaseline = "middle";
    const fontSize = small ? 12.5 : 15;
    g.font = `600 ${fontSize}px${FONT}`;
    HUBS.forEach((hub, i) => {
      const alpha = visibility(i);
      const r = mix(small ? 4 : 7, unit * (i ? 2.1 : 3.4), toGraph);
      g.globalAlpha = 1;
      dot(hubs[i], r + 3, "#FFFFFF");
      g.globalAlpha = alpha;
      dot(hubs[i], r, i ? EMERALD : INK);

      const tw = g.measureText(hub.label).width;
      const x = clamp(hubs[i][0], tw / 2 + 12, w - tw / 2 - 12);
      const y = hubs[i][1] + r + fontSize;
      g.globalAlpha = 0.9;
      g.fillStyle = "#FFFFFF";
      g.fillRect(x - tw / 2 - 5, y - fontSize * 0.72, tw + 10, fontSize * 1.44);
      g.globalAlpha = Math.max(alpha, 0.45);
      g.fillStyle = INK;
      g.fillText(hub.label, x, y + 1);
    });

    if (toGap > 0 && toAnswer < 1) {
      const text = "Belum ada paper";
      g.font = `600 ${small ? 13 : 15}px${FONT}`;
      const tw = g.measureText(text).width + 26;
      const th = small ? 28 : 34;
      const x = Math.min((gapA[0] + gapB[0]) / 2, w - tw / 2 - 10);
      const y = (gapA[1] + gapB[1]) / 2;
      g.globalAlpha = ease((toGap - 0.5) * 2) * (1 - toAnswer);
      g.fillStyle = "#FEF3C7";
      g.beginPath();
      g.roundRect(x - tw / 2, y - th / 2, tw, th, 9);
      g.fill();
      g.fillStyle = "#78350F";
      g.fillText(text, x, y + 1);
    }

    if (toAnswer > 0) {
      // Dua paper sumber di antara Stunting dan Sanitasi.
      const [from, , to] = hubs;
      const dx = to[0] - from[0];
      const dy = to[1] - from[1];
      const length = Math.hypot(dx, dy);
      const r = (small ? 13 : 17) * toAnswer;
      const sources = [
        { along: 0.42, side: 1 },
        { along: 0.58, side: -1 },
      ];
      g.globalAlpha = toAnswer;
      g.font = `700 ${small ? 13 : 16}px${FONT}`;
      sources.forEach(({ along, side }, i) => {
        const offset = (unit * 11 * side) / length;
        const at: Point = [
          from[0] + dx * along + dy * offset,
          from[1] + dy * along - dx * offset,
        ];
        g.strokeStyle = RED;
        g.lineWidth = 2;
        line(to, at, from);
        dot(at, r + 4, "#FFFFFF");
        dot(at, r, RED);
        g.fillStyle = "#FFFFFF";
        g.fillText(String(i + 1), at[0], at[1] + 1);
      });
    }
    g.globalAlpha = 1;
  };

  const target = () => {
    const y = -story.getBoundingClientRect().top / (canvas.clientHeight || 1);
    return clamp(y < 1.05 ? y / 1.05 : 1 + (y - 1.05) / 1.12, 0, 4);
  };

  let frame = 0;
  let current: number | null = null;
  const tick = () => {
    frame = 0;
    const to = target();
    if (reduced.matches) current = Math.round(to);
    else if (current === null || Math.abs(to - current) < 0.002) current = to;
    else current = mix(current, to, 0.16);
    draw(current);
    if (!reduced.matches && current !== to) kick();
  };
  const kick = () => {
    if (!frame) frame = requestAnimationFrame(tick);
  };

  const observer = new ResizeObserver(kick);
  observer.observe(canvas);
  window.addEventListener("scroll", kick, { passive: true });
  reduced.addEventListener("change", kick);
  // Kanvas tidak memicu unduhan font seperti DOM, jadi gambar ulang setelah siap.
  document.fonts.ready.then(kick);

  return () => {
    observer.disconnect();
    window.removeEventListener("scroll", kick);
    reduced.removeEventListener("change", kick);
    cancelAnimationFrame(frame);
    frame = -1; // kick() dari fonts.ready setelah unmount jadi no-op
  };
};
