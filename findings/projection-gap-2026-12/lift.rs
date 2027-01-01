// Independent search in layers of total elementary moves.
// Canonical key chooses greatest rotation of three-bit fields plus insertion flag. Last-switch screen
// uses absolute value of a minor formed by acting on co-vectors in reverse.
use std::collections::HashSet;
use std::io::{self, BufRead};
use std::sync::atomic::{AtomicUsize, Ordering};
fn code(t: i32) -> u64 {
    (4 + t) as u64
}
fn key(mut x: u64, n: usize, c: u64) -> u64 {
    if n == 0 {
        return c << 60;
    }
    let mut big = x;
    for _ in 1..n {
        x = (x >> 3) | ((x & 7) << (3 * (n - 1)));
        big = big.max(x)
    }
    big | (c << 60)
}
fn determinant(x: u64, n: usize, h: usize) -> i64 {
    let mut a = [[0i64; 4]; 3];
    for j in 0..h {
        a[j][j] = 1
    }
    for k in 0..n {
        let i = ((x >> (3 * (n - 1 - k))) & 7) as i32 - 4;
        let l = i.unsigned_abs() as usize - 1;
        for row in &mut a[..h] {
            let u = row[l];
            let v = row[l + 1];
            if i > 0 {
                row[l] = 2 * u + v;
                row[l + 1] = -u;
            } else {
                row[l] = -v;
                row[l + 1] = u + 2 * v;
            }
        }
    }
    for j in 0..h {
        a[j][j] -= 1
    }
    match h {
        0 => 1,
        1 => a[0][0].abs(),
        2 => (a[0][0] * a[1][1] - a[0][1] * a[1][0]).abs(),
        3 => (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
            - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
            + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]))
            .abs(),
        _ => unreachable!(),
    }
}
fn search(line: &str) -> String {
    let mut it = line.split_whitespace();
    let name = it.next().unwrap();
    let cap: u64 = it.next().unwrap().parse().unwrap();
    let det: i64 = it.next().unwrap().parse().unwrap();
    let w: Vec<i32> = it.map(|s| s.parse().unwrap()).collect();
    let mut raw = 0;
    for &a in w.iter().rev() {
        raw = raw * 8 + code(a)
    }
    assert_eq!(determinant(raw, w.len(), 3), det);
    assert!(w.len() <= 15 && cap <= 3);
    let mut front = vec![key(raw, w.len(), 0)];
    let mut seen = HashSet::from([front[0]]);
    let mut depth = 0;
    let mut expanded = 0;
    while !front.is_empty() {
        let mut next = Vec::new();
        for u in front {
            let c = u >> 60;
            let mut x = u & ((1 << 59) - 1);
            if x == 0 {
                return format!("{name} {cap} solved {expanded} {depth} {c}");
            }
            expanded += 1;
            if expanded > 11000000 {
                return format!("{name} {cap} cut {expanded} {depth}");
            }
            let n = (66 - x.leading_zeros() as usize) / 3;
            let mut freq = [0; 4];
            for j in 0..n {
                freq[(((x >> (3 * j)) & 7) as i32 - 4).unsigned_abs() as usize] += 1
            }
            let h = freq.iter().rposition(|&a| a > 0).unwrap();
            let mut add = |y, len, c| {
                let k = key(y, len, c) | (u & (1 << 59)) | if len > n { 1 << 59 } else { 0 };
                if seen.insert(k) {
                    next.push(k);
                }
            };
            for _ in 0..n {
                let a = (x & 7) as i32 - 4;
                let b = ((x >> 3) & 7) as i32 - 4;
                let d = ((x >> 6) & 7) as i32 - 4;
                if a.unsigned_abs() as usize == h && freq[h] == 1 {
                    add(x >> 3, n - 1, c)
                }
                if n >= 2 {
                    if a + b == 0 {
                        add(x >> 6, n - 2, c)
                    }
                    if (a.abs() - b.abs()).abs() > 1 {
                        add((x & !63) | (code(a) << 3) | code(b), n, c)
                    }
                }
                if n >= 3
                    && a.abs() == d.abs()
                    && (a.abs() - b.abs()).abs() == 1
                    && !(a == d && a.signum() != b.signum())
                {
                    let y = (x & !511)
                        | code(d.signum() * b.abs())
                        | (code(b.signum() * a.abs()) << 3)
                        | (code(a.signum() * b.abs()) << 6);
                    add(y, n, c)
                }
                if (u & (1 << 59)) == 0 {
                    for g in 1..=h as i32 {
                        for f in [g, -g] {
                            add((x << 6) | (code(-f) << 3) | code(f), n + 2, c)
                        }
                    }
                }
                if c < cap {
                    let y = (x & !7) | code(-a);
                    if c + 1 < cap || determinant(y, n, h) == 1 {
                        add(y, n, c + 1)
                    }
                }
                x = (x >> 3) | ((x & 7) << (3 * (n - 1)));
            }
        }
        front = next;
        depth += 1;
    }
    format!("{name} {cap} empty {expanded} {depth}")
}
fn main() {
    let lines: Vec<_> = io::stdin().lock().lines().map(Result::unwrap).collect();
    let cursor = AtomicUsize::new(0);
    std::thread::scope(|s| {
        for _ in 0..4 {
            s.spawn(|| loop {
                let i = cursor.fetch_add(1, Ordering::Relaxed);
                if i >= lines.len() {
                    break;
                }
                println!("{}", search(&lines[i]));
            });
        }
    });
}
