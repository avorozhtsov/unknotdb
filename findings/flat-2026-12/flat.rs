// Check reachability with at most one flat triangle move on a spherical curve.
// Rust standard library only. Standard input is one JSON array of PD rows per line.
use std::collections::HashSet;
use std::io::{self, BufRead};
const MAX: usize = 96;
#[derive(Clone)]
struct Map {
    edge: [usize; MAX * 4],
    live: u128,
}
#[derive(Clone, Copy, Debug)]
struct Face {
    d: [usize; 3],
    support: u128,
    degree: usize,
}
impl Map {
    fn from_pd(v: &[usize]) -> Self {
        let n = v.len() / 4;
        assert!(n > 0 && n <= MAX && v.len() == 4 * n);
        let mut m = Self {
            edge: [usize::MAX; 4 * MAX],
            live: (1 << n) - 1,
        };
        let mut prev = [usize::MAX; 2 * MAX + 1];
        for (i, &e) in v.iter().enumerate() {
            assert!(1 <= e && e <= 2 * n);
            if prev[e] == usize::MAX {
                prev[e] = i
            } else {
                assert_eq!(m.edge[prev[e]], usize::MAX);
                m.pair(prev[e], i)
            }
        }
        assert!(m.edge[..4 * n].iter().all(|&v| v < 4 * n));
        let mut x = 0;
        let mut used = HashSet::new();
        for _ in 0..2 * n {
            assert!(used.insert(x));
            x = m.edge[x ^ 2]
        }
        assert_eq!(x, 0);
        m
    }
    fn pair(&mut self, i: usize, j: usize) {
        self.edge[i] = j;
        self.edge[j] = i
    }
    fn next(&self, i: usize) -> usize {
        let j = self.edge[i];
        (j & !3) | ((j + 1) & 3)
    }
    fn faces(&self) -> (Vec<Face>, Vec<Face>) {
        let mut small = vec![];
        let mut tri = vec![];
        let mut live = self.live;
        while live != 0 {
            let i = live.trailing_zeros() as usize;
            live &= live - 1;
            for a in 4 * i..4 * i + 4 {
                let b = self.next(a);
                let bit = 1 << i;
                if b == a {
                    small.push(Face {
                        d: [a, 0, 0],
                        support: bit,
                        degree: 1,
                    });
                    continue;
                }
                if b / 4 <= i {
                    continue;
                }
                let c = self.next(b);
                let ab = bit | (1 << (b / 4));
                if c == a {
                    small.push(Face {
                        d: [a, b, 0],
                        support: ab,
                        degree: 2,
                    });
                    continue;
                }
                if c / 4 > i && c / 4 != b / 4 && self.next(c) == a {
                    tri.push(Face {
                        d: [a, b, c],
                        support: ab | (1 << (c / 4)),
                        degree: 3,
                    })
                }
            }
        }
        (small, tri)
    }
    fn erase(&mut self, f: Face) {
        for &a in &f.d[..f.degree] {
            let v = a & !3;
            for i in v..v + 2 {
                let x = self.edge[i];
                let y = self.edge[i ^ 2];
                if x != i ^ 2 {
                    self.pair(x, y)
                }
            }
        }
        self.live &= !f.support
    }
    fn slide(&mut self, f: Face) {
        // A flat triangle slide exchanges the two ends of each face edge
        // along its strand. Conjugate the edge pairing by that swap on
        // the external darts, translating each internal dart to its opposite.
        let mut perm: [usize; 4 * MAX] = std::array::from_fn(|i| i);
        for a in f.d {
            let b = self.edge[a];
            perm[a] = a ^ 2;
            perm[b] = b ^ 2;
            perm[a ^ 2] = b;
            perm[b ^ 2] = a;
        }
        let old = self.edge;
        for i in 0..4 * MAX {
            if self.live >> (i / 4) & 1 == 1 {
                self.edge[perm[i]] = perm[old[i]]
            }
        }
    }
    fn reduce(mut self) -> u32 {
        'reduce: loop {
            let mut live = self.live;
            while live != 0 {
                let i = live.trailing_zeros() as usize;
                live &= live - 1;
                for a in 4 * i..4 * i + 4 {
                    let b = self.next(a);
                    if b == a {
                        self.erase(Face {
                            d: [a, 0, 0],
                            support: 1 << i,
                            degree: 1,
                        });
                        continue 'reduce;
                    }
                    if b / 4 > i && self.next(b) == a {
                        self.erase(Face {
                            d: [a, b, 0],
                            support: (1 << i) | (1 << (b / 4)),
                            degree: 2,
                        });
                        continue 'reduce;
                    }
                }
            }
            return self.live.count_ones();
        }
    }
}
#[derive(Default)]
struct Scan {
    seen: HashSet<u128>,
    trials: usize,
    arcs: usize,
}
impl Scan {
    fn possible(&mut self, m: &Map) -> bool {
        if !self.seen.insert(m.live) {
            return false;
        }
        let (small, tri) = m.faces();
        if m.live == 0 {
            return true;
        }
        for t in tri {
            self.trials += 1;
            let mut y = m.clone();
            y.slide(t);
            if y.reduce() == 0 {
                return true;
            }
        }
        for q in small {
            self.arcs += 1;
            if self.seen.contains(&(m.live & !q.support)) {
                continue;
            }
            let mut y = m.clone();
            y.erase(q);
            if self.possible(&y) {
                return true;
            }
        }
        false
    }
}
fn main() {
    for line in io::stdin().lock().lines() {
        let l = line.unwrap();
        let pd: Vec<usize> = l
            .split(|c: char| !c.is_ascii_digit())
            .filter(|v| !v.is_empty())
            .map(|v| v.parse().unwrap())
            .collect();
        let m = Map::from_pd(&pd);
        let mut s = Scan::default();
        let residual = m.clone().reduce();
        let possible = s.possible(&m);
        println!(
            "{} {} {} {} {}",
            residual,
            possible,
            s.seen.len(),
            s.arcs,
            s.trials
        )
    }
}
