fn bracket_obstruction(pd: &Knot, mask: u64) -> bool {
    use std::collections::BTreeMap;
    fn join(a: &mut [u8; 4 * N], i: usize, j: usize) -> i64 {
        let (p, q) = (a[i] as usize, a[j] as usize);
        a[i] = 255;
        a[j] = 255;
        if p == j {
            assert_eq!(q, i);
            return 1;
        }
        a[p] = q as u8;
        a[q] = p as u8;
        0
    }
    let (x, y) = (3i64, 21846i64);
    assert_eq!(x * y % P, 1);
    let delta = (-x * x - y * y).rem_euclid(P);
    let mut w = 0i32;
    let mut arc = [None; M];
    let mut start = [255u8; 4 * N];
    for (i, &(a, b, s)) in pd.iter().enumerate() {
        let (u, o, sign) = if mask >> i & 1 == 0 {
            (a, b, s)
        } else {
            (b, a, -s)
        };
        w += sign;
        let c = (u + 1) % M;
        let d = (o + 1) % M;
        let row = if sign > 0 { [u, d, c, o] } else { [u, o, c, d] };
        for (j, &v) in row.iter().enumerate() {
            let k = 4 * i + j;
            if let Some(h) = arc[v] {
                start[k] = h as u8;
                start[h] = k as u8;
            } else {
                arc[v] = Some(k);
            }
        }
    }
    assert!(!start.contains(&255));
    let mut pool = BTreeMap::from([(start, 1i64)]);
    let mut active = [true; N];
    for _ in 0..N {
        let c = (0..N)
            .filter(|&j| active[j])
            .min_by_key(|&j| {
                (4 * j..4 * j + 4)
                    .filter(|&p| active[start[p] as usize / 4])
                    .count()
            })
            .unwrap();
        active[c] = false;
        let i = c * 4;
        let mut next = BTreeMap::new();
        for (a, v) in pool {
            for (j, k, r) in [(1, 3, x), (3, 1, y)] {
                let mut b = a;
                let circles = join(&mut b, i, i + j) + join(&mut b, i + 2, i + k);
                let mut q = v * r % P;
                for _ in 0..circles {
                    q = q * delta % P;
                }
                let slot = next.entry(b).or_insert(0i64);
                *slot = (*slot + q) % P;
            }
        }
        pool = next;
    }
    assert_eq!(pool.len(), 1);
    let z = pool[&[255; 4 * N]];
    [x, y].iter().all(|&q| {
        let mut unknot = delta;
        for _ in 0..w.unsigned_abs() {
            unknot = (-unknot * q * q * q).rem_euclid(P);
        }
        z != unknot
    })
}
