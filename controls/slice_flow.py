"""One-slice magnetic source under three-dimensional Wilson flow in 4D SU(3) lattice gauge theory.

Scope. Periodic N^4 lattice, Wilson action, directions 0,1,2 spatial and 3 time. The 4D
measure is sampled by controls/line_lifetime.py (Lattice: Cabibbo-Marinari heatbath plus n_or
overrelaxation passes, R replicas in one batch). At each measurement the spatial links of all
N time slices are copied and every slice is flowed by the Wilson flow of its own
three-dimensional plaquette action,
    dV/dt = Z(V) V,   Z = -P_TA(V S),
S the sum of the four spatial staples of the link and P_TA(M) = (M - M^dag)/2 - tr(M - M^dag)/6.
Temporal links and other slices never enter. In the small-field limit each transverse mode
decays as exp(-t khat^2), khat^2 = sum_i 4 sin^2(k_i/2), so the smearing radius is sqrt(8t)
(Luscher's normalization, arXiv:1006.4518; the self-test fixes it on a free field). Integrator:
Luscher's third-order Runge-Kutta scheme; exp of the 3x3 algebra element is the Taylor series
of X/2^k reduced to degree two by Cayley-Hamilton, then squared k times (error near 1e-15).

Measured at t = 0 and at each requested flow time, per slice x3:
    S_P(x3) = sum_x 2 sum_{i<j} Re tr(1 - V_ij(x)),
    S_C(x3) = -sum_x sum_{i<j} tr G_ij(x)^2,  G_ij = P_TA(mean of the four leaves at x),
both (1/4) G^a_ij G^a_ij summed over spatial i,j in the continuum. With S -> S - Sref (Sref the
replica-and-slice mean of the first measurement) the program sums, per replica, block, flow
time and definition, Sbar = (1/N) sum_x3 S(x3) and G(tau) = (1/N) sum_x3 S(x3) S(x3+tau),
tau = 0..N/2.

Not claimed. This is a finite-lattice Monte Carlo measurement at the given beta, N and flow
times. It gives no bound, makes no fit and says nothing about the continuum or
infinite-volume limit.

  --check                                     self-test, ends with "pass"
  --side N --beta B ... --flow-times 1,2,4    production run, JSON with --out
"""
import argparse
import json
import math
import time
from types import SimpleNamespace

import numpy as np

import line_lifetime as ll

CUDA_FLOW = r"""
// Flow field F of shape (R, 3, V, 3, 3): link (r, i, s) at F[9l], l = (3r + i)V + s, s = idx(x).
// Neighbours move in x0, x1, x2 only, so every slice x3 is its own periodic N^3 lattice.

__device__ __forceinline__ M3 ta(const M3& m) {          // (m - m^dag)/2 - tr(m - m^dag)/6
    M3 z;
    #pragma unroll
    for (int i=0; i<3; ++i)
        #pragma unroll
        for (int j=0; j<3; ++j) {
            double2 a = m.e[3*i+j], b = m.e[3*j+i];
            z.e[3*i+j] = make_double2(.5*(a.x - b.x), .5*(a.y + b.y)); }
    double t = (z.e[0].y + z.e[4].y + z.e[8].y)/3.;
    z.e[0].y -= t; z.e[4].y -= t; z.e[8].y -= t;
    return z; }

__device__ __forceinline__ M3 zero3() { M3 z;
    #pragma unroll
    for (int k=0; k<9; ++k) z.e[k] = make_double2(0., 0.);
    return z; }

__device__ __forceinline__ void addto(M3& a, const M3& b) {
    #pragma unroll
    for (int k=0; k<9; ++k) a.e[k] = cadd(a.e[k], b.e[k]); }

__device__ __forceinline__ long long hop_ij(int N, const int* x, int i, int di, int j, int dj) {
    int y[4] = {x[0], x[1], x[2], x[3]};
    y[i] = (y[i] + di + N) % N; y[j] = (y[j] + dj + N) % N; return idx(N, y); }

__device__ __forceinline__ double2 det3(const M3& m) {
    double2 a = cmul(m.e[4], m.e[8]), b = cmul(m.e[5], m.e[7]);
    double2 c = cmul(m.e[3], m.e[8]), d = cmul(m.e[5], m.e[6]);
    double2 f = cmul(m.e[3], m.e[7]), g = cmul(m.e[4], m.e[6]);
    double2 r = cmul(m.e[0], make_double2(a.x - b.x, a.y - b.y));
    r = cadd(r, cscale(cmul(m.e[1], make_double2(c.x - d.x, c.y - d.y)), -1.));
    return cadd(r, cmul(m.e[2], make_double2(f.x - g.x, f.y - g.y))); }

// exp(X) for traceless X, scaled Taylor series reduced by Cayley-Hamilton: Y = X/2^k with
// Frobenius norm v <= 2, Y^3 = p Y + d (p = tr Y^2/2, d = det Y), so Y^n/n! = a + b Y + c Y^2
// with a scalar recursion; the sum stops at the first n with v^(n+1)/(n+1)! < 1e-17, then
// the result is squared k times.
__device__ M3 expm(M3 X) {
    double v = 0.;
    #pragma unroll
    for (int q=0; q<9; ++q) v += X.e[q].x*X.e[q].x + X.e[q].y*X.e[q].y;
    v = sqrt(v);
    int k = 0;
    while (v > 2.) { v *= .5; ++k; }
    double sc = ldexp(1., -k);
    #pragma unroll
    for (int q=0; q<9; ++q) X.e[q] = cscale(X.e[q], sc);
    M3 X2 = mul(X, X);
    double2 p = cscale(trace(X2), .5), d = det3(X);
    double2 a = make_double2(1., 0.), b = make_double2(0., 0.), c = b, f0 = a, f1 = b, f2 = b;
    double bound = v;                                     // v^n/n! bounds |Y^n/n!|
    for (int n=1; bound > 1e-17; ++n) {                   // (a, b, c) of Y^n/n!
        double2 an = cmul(c, d), bn = cadd(a, cmul(c, p));
        a = cscale(an, 1./n); c = cscale(b, 1./n); b = cscale(bn, 1./n);
        f0 = cadd(f0, a); f1 = cadd(f1, b); f2 = cadd(f2, c);
        bound *= v/(n + 1);
    }
    M3 P;
    #pragma unroll
    for (int q=0; q<9; ++q) P.e[q] = cadd(cmul(f1, X.e[q]), cmul(f2, X2.e[q]));
    P.e[0] = cadd(P.e[0], f0); P.e[4] = cadd(P.e[4], f0); P.e[8] = cadd(P.e[8], f0);
    for (int j=0; j<k; ++j) P = mul(P, P);
    return P; }

extern "C" __global__ void expm_batch(const double2* X, double2* Y, long long n) {
    long long l = blockIdx.x*(long long)blockDim.x + threadIdx.x;
    if (l < n) st(Y + 9*l, expm(ld(X + 9*l))); }

// One RK3 stage for every spatial link of every slice and replica:
// Z <- ca Z(F) + cb Z, Z(F) = -P_TA(F_i(x) S), S the four staples in the planes (i, j), j spatial.
extern "C" __global__ void flow_force(const double2* F, double2* Z, int R, int N, double ca, double cb) {
    long long V = (long long)N*N*N*N, l = blockIdx.x*(long long)blockDim.x + threadIdx.x;
    if (l >= 3LL*R*V) return;
    long long s = l % V; int ri = (int)(l / V), r = ri/3, i = ri % 3, x[4];
    coords(N, s, x);
    const double2* Fi = F + (3LL*r + i)*V*9;
    M3 S = zero3();
    for (int j=0; j<3; ++j) {
        if (j == i) continue;
        const double2* Fj = F + (3LL*r + j)*V*9;
        long long xm = hop(N, x, j, -1);
        M3 a = mul_nd(mul_nd(ld(Fj + hop(N, x, i, 1)*9), ld(Fi + hop(N, x, j, 1)*9)), ld(Fj + s*9));
        M3 b = mul_dn(mul(ld(Fi + xm*9), ld(Fj + hop2(N, x, i, j)*9)), ld(Fj + xm*9));
        addto(S, a); addto(S, b);
    }
    M3 g = ta(mul(ld(F + 9*l), S)), z;
    if (cb == 0.) {
        #pragma unroll
        for (int k=0; k<9; ++k) z.e[k] = cscale(g.e[k], -ca);
    } else {
        M3 zo = ld(Z + 9*l);
        #pragma unroll
        for (int k=0; k<9; ++k) z.e[k] = cadd(cscale(g.e[k], -ca), cscale(zo.e[k], cb));
    }
    st(Z + 9*l, z); }

extern "C" __global__ void flow_exp(double2* F, const double2* Z, long long n) {
    long long l = blockIdx.x*(long long)blockDim.x + threadIdx.x;
    if (l < n) st(F + 9*l, mul(expm(ld(Z + 9*l)), ld(F + 9*l))); }

// Per-site energies, l = rV + s: e[l] = 2 sum_{i<j} Re tr(1 - P_ij(x)) and
// e[RV + l] = sum_{i<j} |G_ij(x)|^2 = -sum tr G_ij^2, G_ij = P_TA of the mean of the four
// counterclockwise leaves at x in the plane (i, j).
extern "C" __global__ void slice_energy(const double2* F, double* e, int R, int N) {
    long long V = (long long)N*N*N*N, l = blockIdx.x*(long long)blockDim.x + threadIdx.x;
    if (l >= (long long)R*V) return;
    int r = (int)(l / V), x[4]; long long s = l % V;
    coords(N, s, x);
    double ep = 0., ec = 0.;
    for (int i=0; i<3; ++i)
        for (int j=i+1; j<3; ++j) {
            const double2* Fi = F + (3LL*r + i)*V*9; const double2* Fj = F + (3LL*r + j)*V*9;
            long long xmi = hop(N, x, i, -1), xmj = hop(N, x, j, -1);
            M3 ui = ld(Fi + s*9), uj = ld(Fj + s*9), uim = ld(Fi + xmi*9), ujm = ld(Fj + xmj*9);
            M3 p1 = mul_nd(mul(ui, ld(Fj + hop(N, x, i, 1)*9)), mul(uj, ld(Fi + hop(N, x, j, 1)*9)));
            M3 p2 = mul(mul_nd(uj, ld(Fi + hop2(N, x, j, i)*9)), mul_dn(ld(Fj + xmi*9), uim));
            long long xmm = hop_ij(N, x, i, -1, j, -1);
            M3 p3 = mul_dn(mul(ld(Fj + xmm*9), uim), mul(ld(Fi + xmm*9), ujm));
            M3 p4 = mul_nd(mul(mul_dn(ujm, ld(Fi + xmj*9)), ld(Fj + hop2(N, x, i, j)*9)), ui);
            ep += 2.*(3. - trace(p1).x);
            addto(p1, p2); addto(p1, p3); addto(p1, p4);
            #pragma unroll
            for (int k=0; k<9; ++k) p1.e[k] = cscale(p1.e[k], .25);
            M3 g = ta(p1);
            #pragma unroll
            for (int k=0; k<9; ++k) ec += g.e[k].x*g.e[k].x + g.e[k].y*g.e[k].y;
        }
    e[l] = ep; e[(long long)R*V + l] = ec; }
"""

BLOCK = 128
RK3 = ((1 / 4, 0.), (8 / 9, -17 / 9), (3 / 4, -1.))   # (ca/eps, cb) of the three stages
cp = None
KF = {}


def init():
    global cp
    device = ll.init()
    cp = ll.cp
    mod = cp.RawModule(code=ll.CUDA_COMMON + CUDA_FLOW, options=("--std=c++14",))
    for name in ("expm_batch", "flow_force", "flow_exp", "slice_energy"):
        KF[name] = mod.get_function(name)
    return device


def grid(n):
    return ((n + BLOCK - 1) // BLOCK,)


class SliceFlow:
    """Flowed copies of the spatial links of all N slices of R replicas."""

    def __init__(self, N, R):
        self.N, self.R, self.V = N, R, N**4
        self.F = cp.empty((R, 3, self.V, 3, 3), dtype=cp.complex128)
        self.Z = cp.empty_like(self.F)
        self.e = cp.empty((2, R, self.V))

    def load(self, U):
        self.F[...] = U[:, :3]

    def step(self, eps):
        """One RK3 step: W1 = exp(Z0/4) W0, W2 = exp(8Z1/9 - 17Z0/36) W1,
        V' = exp(3Z2/4 - 8Z1/9 + 17Z0/36) W2 with Z_k = eps Z(W_k)."""
        n = self.F.size // 9
        for ca, cb in RK3:
            KF["flow_force"](grid(n), (BLOCK,), (self.F, self.Z, ll.i32(self.R), ll.i32(self.N),
                                                 np.float64(ca * eps), np.float64(cb)))
            KF["flow_exp"](grid(n), (BLOCK,), (self.F, self.Z, ll.i64(n)))

    def energies(self):
        """Slice sums on the device, shape (R, 2, N): [:, 0] = S_P, [:, 1] = S_C."""
        N, R = self.N, self.R
        KF["slice_energy"](grid(R * self.V), (BLOCK,), (self.F, self.e, ll.i32(R), ll.i32(N)))
        return self.e.reshape(2, R, N, N**3).sum(axis=3).transpose(1, 0, 2)


def schedule(times, eps_max):
    """(steps, eps) per interval between t = 0, t1, t2, ...; eps = dt/ceil(dt/eps_max)."""
    plan, last = [], 0.
    for t in times:
        dt = t - last
        n = max(1, math.ceil(dt / eps_max - 1e-9))
        plan.append((n, dt / n))
        last = t
    return plan


def measure(flow, U, plan, timer=None):
    """Slice sums at t = 0 and after each interval of the plan, host array (R, F, 2, N).
    timer, if given, receives the seconds spent in RK3 steps."""
    flow.load(U)
    out = [flow.energies()]
    for n, eps in plan:
        cp.cuda.Stream.null.synchronize()
        t0 = time.perf_counter()
        for _ in range(n):
            flow.step(eps)
        cp.cuda.Stream.null.synchronize()
        if timer is not None:
            timer["rk3"] += time.perf_counter() - t0
        out.append(flow.energies())
    return cp.stack(out, axis=1).get()


class Sums:
    """Offset-subtracted per-replica, per-block sums of Sbar and G(tau)."""

    def __init__(self, R, B, F, N):
        self.N = N
        self.count = np.zeros(B, dtype=np.int64)
        self.sbar = np.zeros((R, B, F, 2))
        self.g = np.zeros((R, B, F, 2, N // 2 + 1))
        self.sref = None

    def add(self, S, b):
        if self.sref is None:
            self.sref = S.mean(axis=(0, 3))
        D = S - self.sref[None, :, :, None]
        self.count[b] += 1
        self.sbar[:, b] += D.mean(axis=-1)
        for tau in range(self.N // 2 + 1):
            self.g[:, b, :, :, tau] += (D * np.roll(D, -tau, axis=-1)).mean(axis=-1)


def run(args, record=False):
    """Sample, flow and accumulate. Returns the result dict and, if record, the slice sums."""
    t0 = time.perf_counter()
    device = init()
    N, R, M, B = args.side, args.replicas, args.measurements, args.blocks
    times = [float(t) for t in str(args.flow_times).split(",")]
    if M < 1 or B < 1 or M % B:
        raise SystemExit("--measurements must be a positive multiple of --blocks")
    if times[0] <= 0 or any(b <= a for a, b in zip(times, times[1:])) or args.eps_max <= 0:
        raise SystemExit("--flow-times must be positive and increasing, --eps-max positive")
    plan = schedule(times, args.eps_max)
    lat = ll.Lattice(N, args.beta, R, args.seed, args.nor)
    lat.sweep(args.therm)
    flow = SliceFlow(N, R)
    sums = Sums(R, B, len(times) + 1, N)
    diag, raw, timer = np.zeros((R, 2)), [], {"rk3": 0., "measure": 0.}
    for m in range(M):
        if m:
            lat.sweep(args.gap)
        diag += lat.plaquettes()[:, :2].get()
        t1 = time.perf_counter()
        S = measure(flow, lat.U, plan, timer)
        timer["measure"] += time.perf_counter() - t1
        sums.add(S, m // (M // B))
        if record:
            raw.append(S)
    steps = sum(n for n, _ in plan)
    rk3 = timer["rk3"] / (M * steps)
    sweep = lat.timer["outer"] / lat.sweeps if lat.sweeps else None
    result = {
        "program": "controls/slice_flow.py", "device": device,
        "params": {"side": N, "beta": args.beta, "replicas": R, "therm": args.therm,
                   "measurements": M, "gap": args.gap, "nor": args.nor, "seed": args.seed,
                   "flow_times": times, "eps_max": args.eps_max, "blocks": B},
        "flow_times": [0.] + times, "eps": [e for _, e in plan], "steps": [n for n, _ in plan],
        "blocks": B, "sref": sums.sref.tolist(),
        "sums": {"count": sums.count.tolist(), "sbar": sums.sbar.tolist(), "g": sums.g.tolist()},
        "diag": (diag / M).tolist(),
        "layout": {"sref": "F x 2 [flow time][P, C]: replica-and-slice mean of S on measurement 0",
                   "sbar": "R x B x F x 2: sum over the block's measurements of "
                           "(1/N) sum_x3 (S(x3) - sref)",
                   "g": "R x B x F x 2 x (N/2+1): sum over the block's measurements of "
                        "(1/N) sum_x3 (S(x3) - sref)(S(x3+tau) - sref), tau = 0..N/2",
                   "S": "S_P = sum over the N^3 sites of a slice of 2 sum_{i<j} Re tr(1 - V_ij), "
                        "S_C = same sum of -sum_{i<j} tr G_ij^2 (clover); index 0 = P, 1 = C",
                   "diag": "R x 2: mean spatial, temporal plaquette Re tr U_p/3 of the unflowed "
                           "4D configuration, averaged over measurements",
                   "flow_times": "F entries, index 0 is t = 0; eps, steps per interval"},
        "wall_seconds": time.perf_counter() - t0,
        "throughput": {"sweeps": lat.sweeps, "sweep_seconds": sweep,
                       "rk3_step_seconds": rk3,
                       "rk3_step_in_sweeps": rk3 / sweep if sweep else None,
                       "rk3_steps_per_measurement": steps,
                       "measurement_seconds": timer["measure"] / M,
                       "heatbath": lat.heatbath_stats(),
                       "peak_pool_bytes": int(cp.get_default_memory_pool().total_bytes())},
    }
    return result, (np.array(raw) if record else None)


def summary(res):
    p = res["params"]
    N, R = p["side"], p["replicas"]
    cnt = np.sum(res["sums"]["count"])
    sref = np.array(res["sref"])
    sbar = np.array(res["sums"]["sbar"]).sum(axis=1) / cnt            # R x F x 2
    g = np.array(res["sums"]["g"]).sum(axis=1) / cnt                  # R x F x 2 x (N/2+1)
    conn = g - sbar[..., None]**2
    tp = res["throughput"]
    print(f"{res['device']}: N={N} beta={p['beta']} R={R} M={cnt} wall {res['wall_seconds']:.1f} s; "
          f"RK3 step {tp['rk3_step_seconds']*1e3:.2f} ms = {tp['rk3_step_in_sweeps']:.3f} sweeps, "
          f"{tp['measurement_seconds']:.3f} s per measurement")
    dP, dE = ll.stat(np.array(res["diag"]))
    print(f"unflowed plaquette: spatial {dP[0]:.6f}({dE[0]*1e6:.0f}) temporal {dP[1]:.6f}({dE[1]*1e6:.0f})")
    print("    t  sqrt(8t)      e_P/site          e_C/site      C_P(tau)/C_P(0), tau = 1..N/2")
    for f, t in enumerate(res["flow_times"]):
        e, de = ll.stat((sbar[:, f] + sref[f]) / N**3)
        c, _ = ll.stat(conn[:, f, 0])
        print(f"{t:5.3f} {math.sqrt(8*t):7.3f}  {e[0]:.6f}({de[0]*1e6:.0f})  {e[1]:.6f}({de[1]*1e6:.0f})  "
              + " ".join(f"{v:+.4f}" for v in c[1:] / c[0]))


# ---------------------------------------------------------------------------- self-test

def dag(m):
    return m.conj().swapaxes(-1, -2)


def ta_np(m):
    z = (m - dag(m)) / 2
    return z - np.trace(z, axis1=-2, axis2=-1)[..., None, None] * np.eye(3) / 3


def expm_np(X):
    w, v = np.linalg.eigh(-1j * X)
    return (v * np.exp(1j * w)[..., None, :]) @ dag(v)


def sh(a, i, d):
    """a(x + d e_i) for a of shape (R, x3, x2, x1, x0, 3, 3)."""
    return np.roll(a, -d, axis=4 - i)


def grid_links(F, N):
    return F.reshape(F.shape[:2] + (N,) * 4 + (3, 3))


def force_np(U):
    """Z(U) = -P_TA(U_i S_i) on links of shape (R, 3, x3, x2, x1, x0, 3, 3)."""
    Z = np.empty_like(U)
    for i in range(3):
        Ui, S = U[:, i], 0
        for j in {0, 1, 2} - {i}:
            Uj = U[:, j]
            S = S + sh(Uj, i, 1) @ dag(sh(Ui, j, 1)) @ dag(Uj) \
                + dag(sh(sh(Uj, i, 1), j, -1)) @ dag(sh(Ui, j, -1)) @ sh(Uj, j, -1)
        Z[:, i] = -ta_np(Ui @ S)
    return Z


def rk3_np(U, eps):
    Z0 = eps * force_np(U)
    W1 = expm_np(Z0 / 4) @ U
    Z1 = eps * force_np(W1)
    W2 = expm_np(8 / 9 * Z1 - 17 / 36 * Z0) @ W1
    Z2 = eps * force_np(W2)
    return expm_np(3 / 4 * Z2 - 8 / 9 * Z1 + 17 / 36 * Z0) @ W2


def energy_np(U):
    """Slice sums (R, 2, N); the leaves are the plaquettes at x-i, x-i-j, x-j transported to x."""
    eP = eC = 0
    for i, j in ((0, 1), (0, 2), (1, 2)):
        Ui, Uj = U[:, i], U[:, j]
        p = Ui @ sh(Uj, i, 1) @ dag(sh(Ui, j, 1)) @ dag(Uj)
        eP = eP + 2 * (3 - np.trace(p, axis1=-2, axis2=-1).real)
        a, b = sh(Ui, i, -1), sh(sh(Ui, i, -1), j, -1) @ sh(Uj, j, -1)
        c = sh(Uj, j, -1)
        q = (p + dag(a) @ sh(p, i, -1) @ a + dag(b) @ sh(sh(p, i, -1), j, -1) @ b
             + dag(c) @ sh(p, j, -1) @ c) / 4
        eC = eC + (np.abs(ta_np(q))**2).sum(axis=(-1, -2))
    return np.stack([eP.sum(axis=(2, 3, 4)), eC.sum(axis=(2, 3, 4))], axis=1)


def require(ok, what):
    if not ok:
        raise ArithmeticError(what)


def thermalized(N, R, seed, sweeps):
    lat = ll.Lattice(N, 6.0, R, seed)
    lat.sweep(sweeps)
    lat.project(lat.U)
    return lat


def free_field_test(rng):
    """Test 2: flowed energy of a small random field against the Fourier prediction."""
    N, R, eta, eps = 8, 2, 1e-3, 1 / 32
    A = eta * ta_np(rng.normal(size=(R, 4, N**4, 3, 3)) + 1j * rng.normal(size=(R, 4, N**4, 3, 3)))
    flow = SliceFlow(N, R)
    times = [0.5, 1.0]
    S = measure(flow, cp.asarray(expm_np(A)), schedule(times, eps))
    got = S[:, :, 0].sum(axis=(0, 2))                                  # total S_P per flow time
    a = grid_links(A[:, :3], N)
    k = 2 * np.pi * np.fft.fftfreq(N)
    khat2 = sum(4 * np.sin(kk / 2)**2 for kk in np.meshgrid(k, k, k, indexing="ij"))
    power = 0
    for i, j in ((0, 1), (0, 2), (1, 2)):
        C = a[:, i] + sh(a[:, j], i, 1) - sh(a[:, i], j, 1) - a[:, j]    # linearized curl
        power = power + (np.abs(np.fft.fftn(C, axes=(2, 3, 4)))**2).sum(axis=(0, 1, 5, 6))
    pred = lambda t: (np.exp(-2 * t * khat2) * power).sum() / N**3
    z = eps * khat2                                    # RK3 amplification of one linear step
    rk = lambda t: ((1 - z + z**2 / 2 - z**3 / 6)**(2 * round(t / eps)) * power).sum() / N**3
    rel = [got[f] / pred(t) - 1 for f, t in enumerate([0.] + times)]
    rel_rk = [got[f] / rk(t) - 1 for f, t in enumerate([0.] + times)]
    print(f"2. free field eta=1e-3, 8^4, eps={eps}: S_P/prediction - 1 at t=0, 0.5, 1: "
          + ", ".join(f"{r:+.2e}" for r in rel))
    print("   against the exact RK3 amplification of each mode instead of exp(-t khat^2): "
          + ", ".join(f"{r:+.2e}" for r in rel_rk))
    sens = [abs(pred(2 * t) / pred(t) - 1) for t in times] + [abs(pred(t / 2) / pred(t) - 1) for t in times]
    print(f"   prediction with t -> 2t or t/2 differs by at least {min(sens):.2f} (relative)")
    require(max(map(abs, rel)) < 2e-3 and min(sens) > 20 * 2e-3, "free-field flow normalization")


def check():
    t_start = time.perf_counter()
    print("Device", init(), "CuPy", cp.__version__, "NumPy", np.__version__)
    rng = np.random.default_rng(20261214)

    # 1. Exponential: SU(3) and agreement with an eigendecomposition.
    n = 4096
    X = ta_np(rng.normal(size=(n, 3, 3)) + 1j * rng.normal(size=(n, 3, 3)))
    X *= (3 * rng.uniform(size=n) / np.linalg.norm(X, axis=(1, 2)))[:, None, None]
    X[:3] *= np.array([0., 1e-9, 1e-5])[:, None, None]
    Y = cp.empty((n, 3, 3), dtype=cp.complex128)
    KF["expm_batch"](grid(n), (BLOCK,), (cp.asarray(X), Y, ll.i64(n)))
    Y = Y.get()
    unit = np.abs(Y @ dag(Y) - np.eye(3)).max()
    det = np.abs(np.linalg.det(Y) - 1).max()
    ref = np.abs(Y - expm_np(X)).max()
    print(f"1. exp, {n} matrices, |X| up to 3: max|YY^dag-1| {unit:.1e}, max|det-1| {det:.1e}, "
          f"max|Y-ref| {ref:.1e}")
    require(unit < 1e-13 and det < 1e-13 and ref < 1e-12, "matrix exponential")

    free_field_test(rng)

    # 3. Monotone flow and unitarity on a thermalized beta = 6 configuration.
    N, R = 8, 2
    lat = thermalized(N, R, 3, 100)
    flow = SliceFlow(N, R)
    flow.load(lat.U)
    E = [flow.energies()[:, 0].get()]
    for _ in range(64):
        flow.step(0.125)
        E.append(flow.energies()[:, 0].get())
    E = np.array(E)
    F = flow.F.reshape(-1, 3, 3)
    unit = float(cp.abs(F @ F.conj().swapaxes(1, 2) - cp.eye(3)).max())
    det = float(cp.abs(cp.linalg.det(F) - 1).max())
    worst = (np.diff(E, axis=0) / E[1:]).max()
    print(f"3. beta=6 8^4, 64 steps eps=0.125: e_P/site {E[0].mean()/N**3:.4f} -> {E[-1].mean()/N**3:.6f}, "
          f"largest step change {worst:+.2e} (must be < 0); max|VV^dag-1| {unit:.1e}, max|det-1| {det:.1e}")
    require(worst < 0 and unit < 1e-12 and det < 1e-12, "monotone decrease or unitarity")

    # 4. Gauge covariance under a random 4D gauge transformation.
    plan = schedule([0.5, 1.0, 2.0], 0.125)
    S1 = measure(flow, lat.U, plan)
    om = cp.asarray(ll.random_su3(rng, (R,) + (N,) * 4))
    U = lat.U.copy().reshape((R, 4) + (N,) * 4 + (3, 3))
    for mu in range(4):
        U[:, mu] = om @ U[:, mu] @ cp.roll(om, -1, axis=4 - mu).conj().swapaxes(-1, -2)
    S2 = measure(flow, U.reshape(lat.U.shape), plan)
    rel = np.abs(S2 / S1 - 1).max()
    print(f"4. random gauge transformation: max relative change of S_P, S_C at t=0,0.5,1,2: {rel:.1e}")
    require(rel < 1e-10, "gauge covariance")

    # 5. Slice locality: new temporal links and new spatial links outside x3 = 0.
    U = lat.U.copy()
    U[:, 3] = cp.asarray(ll.random_su3(rng, (R, N**4)))
    U[:, :3, N**3:] = cp.asarray(ll.random_su3(rng, (R, 3, N**4 - N**3)))
    S3 = measure(flow, U, plan)
    same = np.array_equal(S3[..., 0], S1[..., 0])
    print(f"5. slice locality: S(x3=0) bit-identical {same}; max |change| elsewhere "
          f"{np.abs(S3[..., 1:] - S1[..., 1:]).max():.2e}")
    require(same, "slice locality")

    # 6. Step-size convergence at t = 1. RK3 is third order: against eps = 1/32 the differences
    # at eps = 1/8 and 1/16 have the ratio (8^-3 - 32^-3)/(16^-3 - 32^-3) = 9.
    Sa, Sb, Sc = (measure(flow, lat.U, schedule([1.0], e))[:, 1] for e in (0.125, 0.0625, 0.03125))
    ra, rb = np.abs(Sa / Sc - 1), np.abs(Sb / Sc - 1)
    order = np.abs(Sa - Sc).sum() / np.abs(Sb - Sc).sum()
    print(f"6. t=1, max relative difference to eps=0.03125: eps=0.125 S_P {ra[:, 0].max():.2e} "
          f"S_C {ra[:, 1].max():.2e}; eps=0.0625 S_P {rb[:, 0].max():.2e} S_C {rb[:, 1].max():.2e}; "
          f"ratio {order:.1f} (third order: 9)")
    require(ra.max() < 1e-3 and rb.max() < 1e-4 and 7 < order < 11, "step-size convergence")

    # 7. One RK3 step, e_P and e_C against NumPy on 4^4.
    N, R = 4, 2
    lat = thermalized(N, R, 7, 30)
    flow = SliceFlow(N, R)
    flow.load(lat.U)
    U0 = grid_links(flow.F.get(), N)
    e0 = flow.energies().get()
    flow.step(0.125)
    U1 = rk3_np(U0, 0.125)
    dl = np.abs(grid_links(flow.F.get(), N) - U1).max()
    de = max(np.abs(e0 / energy_np(U0) - 1).max(), np.abs(flow.energies().get() / energy_np(U1) - 1).max())
    print(f"7. NumPy on 4^4: one RK3 step max|dV| {dl:.1e}; e_P, e_C slice sums max relative {de:.1e}")
    require(dl < 1e-12 and de < 1e-12, "RK3 step or energies against NumPy")

    # 8. End-to-end accumulation against an explicit recomputation from the slice sums.
    args = SimpleNamespace(side=8, beta=6.0, replicas=2, therm=20, measurements=6, gap=2, nor=3,
                           seed=5, flow_times="0.5,1", eps_max=0.125, blocks=3)
    res, raw = run(args, record=True)
    M, B, nr, nf, N = 6, 3, 2, 3, 8
    sref = raw[0].mean(axis=(0, 3))
    sbar, g = np.zeros((nr, B, nf, 2)), np.zeros((nr, B, nf, 2, N // 2 + 1))
    for m in range(M):
        for r in range(nr):
            for f in range(nf):
                for d in range(2):
                    s = raw[m, r, f, d] - sref[f, d]
                    sbar[r, m // 2, f, d] += sum(s) / N
                    for tau in range(N // 2 + 1):
                        g[r, m // 2, f, d, tau] += sum(s[x] * s[(x + tau) % N] for x in range(N)) / N
    rel = max(np.abs(np.array(res["sums"]["sbar"]) - sbar).max() / np.abs(sbar).max(),
              np.abs(np.array(res["sums"]["g"]) - g).max() / np.abs(g).max())
    ok = res["sums"]["count"] == [2, 2, 2] and np.allclose(res["sref"], sref, rtol=1e-14)
    print(f"8. end-to-end 8^4 beta=6, M=6, B=3: sbar, g against explicit recomputation, "
          f"max relative {rel:.1e}; RK3 step = {res['throughput']['rk3_step_in_sweeps']:.2f} sweeps")
    require(ok and rel < 1e-10, "accumulation")
    print(f"check: {time.perf_counter()-t_start:.0f} s, all assertions pass")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="self-test")
    ap.add_argument("--side", type=int, default=8)
    ap.add_argument("--beta", type=float, default=6.0)
    ap.add_argument("--replicas", type=int, default=8)
    ap.add_argument("--therm", type=int, default=200)
    ap.add_argument("--measurements", type=int, default=10)
    ap.add_argument("--gap", type=int, default=10, help="outer sweeps between measurements")
    ap.add_argument("--nor", type=int, default=3, help="overrelaxation passes per sweep")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--flow-times", default="1,2,4", help="increasing flow times, comma-separated")
    ap.add_argument("--eps-max", type=float, default=0.125, help="largest RK3 step")
    ap.add_argument("--blocks", type=int, default=10, help="blocks of consecutive measurements")
    ap.add_argument("--out", help="JSON output path")
    args = ap.parse_args()
    if args.check:
        check()
        return
    res, _ = run(args)
    if args.out:
        with open(args.out, "w") as fh:
            json.dump(res, fh)
    summary(res)


if __name__ == "__main__":
    main()
