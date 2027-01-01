// Standalone checker for fixed projections. All u64 determinant operations
// are in Z/(2^64). Only odd pivots are inverted. No floating point.
include!("bracket.rs");
use std::io::{self, Read};
use std::num::Wrapping as W;
const M: usize = 2 * N;
const P: i64 = 65537;
type Ring = W<u64>;
type Table = [[Ring; N]; N];
type Knot = [(usize, usize, i32); N];

fn inverse(x: Ring) -> Ring {
    assert_eq!(x.0 & 1, 1);
    let mut v = W(1);
    for _ in 0..6 {
        v *= W(2) - x * v;
    }
    assert_eq!(x * v, W(1));
    v
}
fn parse() -> Knot {
    let mut text = String::new();
    io::stdin().read_to_string(&mut text).unwrap();
    let a: Vec<usize> = text
        .split(|c: char| !c.is_ascii_digit())
        .filter(|w| !w.is_empty())
        .map(|w| w.parse::<usize>().unwrap() - 1)
        .collect();
    assert_eq!(a.len(), N * 4);
    let mut v = [(0, 0, 0); N];
    let mut e = [0i32; M];
    for (i, c) in a.chunks_exact(4).enumerate() {
        let [x, b, y, d] = [c[0], c[1], c[2], c[3]];
        let (z, sign) = if (d + 1) % M == b {
            (d, 1)
        } else {
            assert_eq!((b + 1) % M, d);
            (b, -1)
        };
        assert_eq!((x + 1) % M, y);
        assert_ne!(x, z);
        assert_eq!(e[x], 0);
        assert_eq!(e[z], 0);
        e[x] = -sign;
        e[z] = sign;
        v[i] = (x, z, sign);
    }
    for i in 1..M {
        e[i] += e[i - 1];
    }
    assert_eq!(e[M - 1], 0);
    for &(x, z, s) in &v {
        assert_eq!(e[z] - e[x], s);
    }
    v
}
fn update(v: &Knot) -> (Ring, Table) {
    // Rows are successive visits. Variables are incoming arc colors.
    // Drop row and column M-1. Their storage stays zero.
    let mut a = [[W(0u64); M]; M];
    let mut z = a;
    for i in 0..M - 1 {
        a[i][i] = W(0u64) - W(1u64);
        a[i][i + 1] = W(1);
        z[i][i] = W(1);
    }
    for &(i, j, _) in v {
        a[i][i] += W(2);
        a[i][j] -= W(2);
    }
    let mut det = W(1);
    for k in 0..M - 1 {
        det *= a[k][k];
        let r = inverse(a[k][k]);
        for j in 0..M - 1 {
            a[k][j] *= r;
            z[k][j] *= r;
        }
        for i in 0..M - 1 {
            if k == i {
                continue;
            }
            let f = a[i][k];
            for j in 0..M - 1 {
                a[i][j] = a[i][j] - a[k][j] * f;
                z[i][j] = z[i][j] - z[k][j] * f;
            }
        }
    }
    let mut h = [[W(0); N]; N];
    for (i, &(x, y, _)) in v.iter().enumerate() {
        for (j, &(p, q, _)) in v.iter().enumerate() {
            h[i][j] = W(u64::from(i == j)) - W(2) * (z[x][p] + z[x][q] - z[y][p] - z[y][q]);
        }
    }
    (det, h)
}
// Independent compressed Wirtinger minor at t=2 or t=-1 over F_65537.
// First eliminate the equality at each overpass.
fn value(v: &Knot, mask: u64, t: i64) -> i64 {
    let mut at = [N; M];
    let mut over = [0; N];
    let mut sign = [0; N];
    for (c, &(x, y, s)) in v.iter().enumerate() {
        let (a, b, h) = if mask >> c & 1 == 0 {
            (x, y, s)
        } else {
            (y, x, -s)
        };
        at[a] = c;
        over[c] = b;
        sign[c] = h;
    }
    let mut arc = [0; M];
    let mut last = *at.iter().rev().find(|&&k| k != N).unwrap();
    let mut m = [[0i64; N]; N];
    for i in 0..M {
        arc[i] = last;
        if at[i] != N {
            last = at[i];
        }
    }
    for i in 0..M {
        let c = at[i];
        if c == N {
            continue;
        }
        let u = if t == -1 || sign[c] == 1 { t } else { 32769 };
        m[c][c] += 1;
        m[c][arc[i]] -= u;
        m[c][arc[over[c]]] += u - 1;
    }
    let mut det = 1;
    for i in 0..N - 1 {
        let Some(k) = (i..N - 1).find(|&k| m[k][i] % P != 0) else {
            return 0;
        };
        if i != k {
            det = -det;
            m.swap(i, k);
        }
        let pivot = m[i][i] % P;
        det = det * pivot % P;
        let mut inv = pivot;
        for _ in 1..16 {
            inv = (inv * inv % P) * pivot % P;
        }
        assert_eq!((pivot * inv).rem_euclid(P), 1);
        for k in i + 1..N - 1 {
            if m[k][i] == 0 {
                continue;
            }
            let q = inv * m[k][i] % P;
            for j in i + 1..N - 1 {
                m[k][j] = (m[k][j] - q * m[i][j]) % P;
            }
        }
    }
    det.rem_euclid(P)
}
fn power(x: i64) -> bool {
    let y = x.min(P - x);
    y > 0 && (y & (y - 1)) == 0
}
