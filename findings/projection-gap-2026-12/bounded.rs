// Independent search in layers of total elementary moves.
// Canonical key chooses greatest rotation of three-bit fields plus insertion flag. Last-switch screen
// uses absolute value of a minor formed by acting on co-vectors in reverse.
use std::collections::HashSet;
use std::io::{self, BufRead};
use std::sync::atomic::{AtomicUsize, Ordering};
fn code(t: i32) -> u64 {
    (if t < 0 { 4 + t } else { t + 3 }) as u64
}
fn val(k: u64) -> i32 {
    let v = (k & 7) as i32;
    if v < 4 {
        v - 4
    } else {
        v - 3
    }
}
fn key(mut x: u64, n: usize, c: u64) -> u64 {
    if n == 0 {
        return c << 60;
    }
    assert!(n <= 18);
    let mut big = x;
    for _ in 1..n {
        x = (x >> 3) | ((x & 7) << (3 * (n - 1)));
        big = big.max(x)
    }
    big | (c << 60) | (1 << (3 * n))
}
fn determinant(x: u64, n: usize, h: usize) -> i64 {
    let mut a = [[0i64; 5]; 4];
    for j in 0..h {
        a[j][j] = 1
    }
    for k in 0..n {
        let i = val(x >> (3 * (n - 1 - k)));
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
        4 => {
            let mut tot = 0;
            for j in 0..4 {
                let i = (j + 1) % 4;
                let k = (j + 2) % 4;
                let l = (j + 3) % 4;
                let sub = a[1][i] * (a[2][k] * a[3][l] - a[3][k] * a[2][l])
                    - a[1][k] * (a[2][i] * a[3][l] - a[3][i] * a[2][l])
                    + a[1][l] * (a[2][i] * a[3][k] - a[3][i] * a[2][k]);
                tot += if j % 2 == 0 {
                    a[0][j] * sub
                } else {
                    -a[0][j] * sub
                };
            }
            tot.abs()
        }
        _ => unreachable!(),
    }
}
fn search(line: &str) -> String {
    let mut it = line.split_whitespace();
    let mode: u64 = it.next().unwrap().parse().unwrap();
    let name = it.next().unwrap();
    let cap: u64 = it.next().unwrap().parse().unwrap();
    let det: i64 = it.next().unwrap().parse().unwrap();
    let w: Vec<i32> = it.map(|s| s.parse().unwrap()).collect();
    let mut raw = 0;
    for &a in w.iter().rev() {
        raw = raw * 8 + code(a)
    }
    assert_eq!(determinant(raw, w.len(), 3), det);
    assert!(w.len() <= 15 && cap <= 5 && ((mode <= 3) || (w.len() <= 11 && cap == 0 && mode <= 6)));
    let mut front = vec![key(raw, w.len(), 0)];
    let mut seen = HashSet::from([front[0]]);
    let mut depth = 0;
    let mut expanded = 0;
    while !front.is_empty() {
        let mut next = Vec::new();
        for u in front {
            let c = u >> 60;
            let mut x = u & ((1 << 57) - 1);
            if x == 0 {
                return format!("{name} {mode} {cap} solved {expanded} {depth} {c}");
            }
            expanded += 1;
            if expanded > 11000000 {
                return format!("{name} {mode} {cap} cut {expanded} {depth}");
            }
            let n = (63 - x.leading_zeros() as usize) / 3;
            x ^= 1 << (3 * n);
            let mut freq = [0; 5];
            for j in 0..n {
                freq[(val(x >> (3 * j))).unsigned_abs() as usize] += 1
            }
            let h = freq.iter().rposition(|&a| a > 0).unwrap();
            let mut add = |y, len, c| {
                let k = key(y, len, c)
                    | ((u & (7 << 57))
                        + if len == n + 2 {
                            1 << 57
                        } else if len == n + 1 {
                            1 << 59
                        } else {
                            0
                        });
                if seen.insert(k) {
                    next.push(k);
                }
            };
            for _ in 0..n {
                let a = val(x);
                let b = val(x >> 3);
                let d = val(x >> 6);
                if a.unsigned_abs() as usize == h && freq[h] == 1 {
                    add(x >> 3, n - 1, c)
                }
                if a.abs() == 1 && freq[1] == 1 {
                    let mut low = 0;
                    for j in (1..n).rev() {
                        let v = val(x >> (3 * j));
                        low = (low << 3) | code(v - v.signum());
                    }
                    add(low, n - 1, c)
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
                let pairs = (u >> 57) & 3;
                if (mode == 1 && pairs < 1)
                    || (mode == 4 && pairs < 2)
                    || (mode == 5 && pairs < 1)
                    || (mode == 6 && pairs < 3)
                {
                    for g in 1..=h as i32 {
                        for f in [g, -g] {
                            add((x << 6) | (code(-f) << 3) | code(f), n + 2, c)
                        }
                    }
                }
                if (u & (1 << 59)) == 0 && (mode == 3 || mode == 5) && h == 3 {
                    for sign in [1, -1] {
                        add((x << 3) | code(4 * sign), n + 1, c);
                        if mode == 3 || mode == 5 {
                            let mut low = 0;
                            for j in (0..n).rev() {
                                let v = val(x >> (3 * j));
                                low = (low << 3) | code(v + v.signum());
                            }
                            add((low << 3) | code(sign), n + 1, c)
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
    format!("{name} {mode} {cap} empty {expanded} {depth}")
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
