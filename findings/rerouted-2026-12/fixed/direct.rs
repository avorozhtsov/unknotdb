include!("../../seifert-2026-12/fixed/colorings.rs");
struct Audit {
    pd: Knot,
    counts: [[u64; 3]; 10],
}
impl Audit {
    #[inline(always)]
    fn check(&mut self, mask: u64, size: usize, det: Ring) {
        assert!(size <= CAP);
        self.counts[size][0] += 1;
        if det.0 != 1 && det.0 != u64::MAX {
            return;
        }
        self.counts[size][1] += 1;
        let fox = value(&self.pd, mask, -1);
        assert_eq!(fox.min(P - fox), 1);
        if power(value(&self.pd, mask, 2)) {
            self.counts[size][2] += 1;
            assert!(bracket_obstruction(&self.pd, mask), "undecided {mask:x}");
        }
    }
    fn branch(&mut self, h: &Table, base: Ring, mask: u64, start: usize, size: usize) {
        self.check(mask, size, base);
        if size == CAP {
            return;
        }
        let mut next = [[W(0); N]; N];
        for i in start..N {
            let bit = mask | (1 << i);
            let det = base * h[i][i];
            if size + 2 == CAP {
                self.check(bit, size + 1, det);
                for j in i + 1..N {
                    self.check(
                        bit | (1 << j),
                        size + 2,
                        base * (h[i][i] * h[j][j] - h[i][j] * h[j][i]),
                    );
                }
            } else {
                let inv = inverse(h[i][i]);
                for j in i + 1..N {
                    let r = h[j][i] * inv;
                    for k in i + 1..N {
                        next[j][k] = h[j][k] - r * h[i][k];
                    }
                }
                self.branch(&next, det, bit, i + 1, size + 1);
            }
        }
    }
}
fn verify<const K: usize>(known: [usize; K], expected: u64) {
    assert_eq!(CAP + 1, K);
    let pd = parse();
    let mut switched = pd;
    let mut mask = 0u64;
    for i in known {
        let (a, b, s) = switched[i];
        switched[i] = (b, a, -s);
        mask |= 1 << i;
    }
    assert_eq!(mask.count_ones() as usize, K);
    let (direct, _) = update(&switched);
    assert_eq!(direct.0.min((W(0) - direct).0), 1);
    assert!(power(value(&pd, mask, 2)) && !bracket_obstruction(&pd, mask));
    assert!(bracket_obstruction(&pd, 0));
    let (det, h) = update(&pd);
    assert_eq!(det.0.min((W(0) - det).0), expected);
    for i in 0..N {
        for j in 0..i {
            let mut flipped = pd;
            for k in [i, j] {
                let (x, y, s) = flipped[k];
                flipped[k] = (y, x, -s);
            }
            let (base, _) = update(&flipped);
            assert_eq!(base, det * (h[i][i] * h[j][j] - h[i][j] * h[j][i]));
        }
    }
    let mut audit = Audit {
        pd,
        counts: [[0; 3]; 10],
    };
    audit.branch(&h, det, 0, 0, 0);
    let mut n = 1;
    for i in 0..=CAP {
        assert_eq!(n, audit.counts[i][0]);
        n = n * (N - i) as u64 / (i + 1) as u64;
    }
    println!("{:?}", &audit.counts[..=CAP]);
}
