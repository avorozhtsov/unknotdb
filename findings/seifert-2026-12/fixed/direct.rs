const N: usize = 48;
include!("colorings.rs");
struct Audit {
    pd: Knot,
    counts: [[u64; 3]; 10],
}
impl Audit {
    #[inline(always)]
    fn check(&mut self, mask: u64, size: usize, det: Ring) {
        assert_eq!(size, 8);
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
        let mut next = [[W(0); N]; N];
        for i in start..34 {
            let bit = mask | (1 << i);
            let det = base * h[i][i];
            if size == 6 {
                for j in i + 1..34 {
                    self.check(
                        bit | (1 << j),
                        8,
                        base * (h[i][i] * h[j][j] - h[i][j] * h[j][i]),
                    );
                }
            } else {
                let inv = inverse(h[i][i]);
                for j in i + 1..34 {
                    let r = h[j][i] * inv;
                    for k in i + 1..34 {
                        next[j][k] = h[j][k] - r * h[i][k];
                    }
                }
                self.branch(&next, det, bit, i + 1, size + 1);
            }
        }
    }
}
fn main() {
    let mut pd = parse();
    let known = [28usize, 1, 4, 5, 6, 16, 17, 38, 39];
    let mut switched = pd;
    let mut mask = 0u64;
    for i in known {
        let (a, b, s) = switched[i];
        switched[i] = (b, a, -s);
        mask |= 1 << i;
    }
    let (direct, _) = update(&switched);
    assert_eq!(direct.0.min((W(0) - direct).0), 1);
    assert!(power(value(&pd, mask, 2)) && !bracket_obstruction(&pd, mask));
    assert!(bracket_obstruction(&pd, 0));
    pd.sort_by_key(|&(_, _, s)| s);
    assert_eq!(pd.iter().filter(|z| z.2 < 0).count(), 34);
    let (det, h) = update(&pd);
    assert_eq!(det.0.min((W(0) - det).0), 1805);
    // Independently rebuild sample minors before starting the enumeration.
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
    println!(
        "direct sets, Fox survivors, bracket tests {:?}",
        audit.counts[8]
    );
    assert_eq!(audit.counts[8], [18156204, 18458, 20]);
    println!("Every eight-change set on the 34 negative sites was excluded.");
}
