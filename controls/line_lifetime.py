"""Conditional lifetime of temporal Wilson lines in 4D SU(3) Wilson lattice gauge theory.

Scope. Periodic N^4 lattice, fundamental SU(3) links, Haar measure, Wilson action
beta * sum_p (1 - Re tr U_p / 3) with one copy of each plaquette; directions 0,1,2 are
spatial, direction 3 is time. The outer chain samples the full measure for R replicas
in one batch: checkerboard Cabibbo-Marinari heatbath over the three SU(2) subgroups
(Kennedy-Pendleton sampling, exact Haar rejection below alpha = 1) plus n_or passes of
SU(2)-subgroup overrelaxation, in double precision. At each measurement two copies A, B
of the temporal links evolve for K inner sweeps that update direction 3 only, with the
spatial links held fixed, so they sample the conditional law of the temporal links.
Measured: line overlaps adj[L] and pair[L][r] of tr(W_A^dag W_B), electric-plaquette
moments of A and B, outer plaquettes and |Polyakov loops|, and the one-layer loop
overlaps loopf[r], loopa[r] (r = 1..N/2) of tr(Loop_A^dag Loop_B) for the r x 1 loop whose
temporal sides are V_A or V_B and whose spatial sides are shared. Per-replica sums only;
no physics fit is made here.

RNG: Philox4x32-10. Key = 64-bit seed. Counter = (draw index, mu*N^4 + site,
replica | stream << 24, launch number); every kernel launch gets a new launch number,
so streams differ per replica, per link and per call. stream 0 = outer, 1 = inner.

  --check                               quick self-test, ends with "pass"
  --side N --beta B ... --out F.json    production run
  --plateau --kmax K ...                overlaps against the number of inner sweeps
"""
import argparse
import json
import sys
import time
import numpy as np

CUDA_COMMON = r"""
typedef unsigned int u32;
typedef unsigned long long u64;
#define MAXTRY 10000

__device__ __forceinline__ double2 cadd(double2 a, double2 b) { return make_double2(a.x+b.x, a.y+b.y); }
__device__ __forceinline__ double2 cmul(double2 a, double2 b) { return make_double2(a.x*b.x-a.y*b.y, a.x*b.y+a.y*b.x); }
__device__ __forceinline__ double2 cmulc(double2 a, double2 b) { return make_double2(a.x*b.x+a.y*b.y, a.y*b.x-a.x*b.y); } // a conj(b)
__device__ __forceinline__ double2 ccmul(double2 a, double2 b) { return make_double2(a.x*b.x+a.y*b.y, a.x*b.y-a.y*b.x); } // conj(a) b
__device__ __forceinline__ double2 cconj(double2 a) { return make_double2(a.x, -a.y); }
__device__ __forceinline__ double2 cscale(double2 a, double s) { return make_double2(s*a.x, s*a.y); }

struct M3 { double2 e[9]; };   // row-major 3x3

__device__ __forceinline__ M3 ld(const double2* p) { M3 m;
    #pragma unroll
    for (int k=0; k<9; ++k) m.e[k] = p[k];
    return m; }
__device__ __forceinline__ void st(double2* p, const M3& m) {
    #pragma unroll
    for (int k=0; k<9; ++k) p[k] = m.e[k]; }
__device__ __forceinline__ M3 mul(const M3& a, const M3& b) { M3 c;      // a b
    #pragma unroll
    for (int i=0; i<3; ++i)
        #pragma unroll
        for (int j=0; j<3; ++j) {
            double2 s = cmul(a.e[3*i], b.e[j]);
            s = cadd(s, cmul(a.e[3*i+1], b.e[3+j]));
            c.e[3*i+j] = cadd(s, cmul(a.e[3*i+2], b.e[6+j])); }
    return c; }
__device__ __forceinline__ M3 mul_nd(const M3& a, const M3& b) { M3 c;   // a b^dag
    #pragma unroll
    for (int i=0; i<3; ++i)
        #pragma unroll
        for (int j=0; j<3; ++j) {
            double2 s = cmulc(a.e[3*i], b.e[3*j]);
            s = cadd(s, cmulc(a.e[3*i+1], b.e[3*j+1]));
            c.e[3*i+j] = cadd(s, cmulc(a.e[3*i+2], b.e[3*j+2])); }
    return c; }
__device__ __forceinline__ M3 mul_dn(const M3& a, const M3& b) { M3 c;   // a^dag b
    #pragma unroll
    for (int i=0; i<3; ++i)
        #pragma unroll
        for (int j=0; j<3; ++j) {
            double2 s = ccmul(a.e[i], b.e[j]);
            s = cadd(s, ccmul(a.e[3+i], b.e[3+j]));
            c.e[3*i+j] = cadd(s, ccmul(a.e[6+i], b.e[6+j])); }
    return c; }
__device__ __forceinline__ double retr_nd(const M3& a, const M3& b) {   // Re tr(a b^dag)
    double s = 0.;
    #pragma unroll
    for (int k=0; k<9; ++k) s += a.e[k].x*b.e[k].x + a.e[k].y*b.e[k].y;
    return s; }
__device__ __forceinline__ double2 trace(const M3& a) { return cadd(cadd(a.e[0], a.e[4]), a.e[8]); }

// Site index s = x0 + N*(x1 + N*(x2 + N*x3)); x3 is time.
__device__ __forceinline__ long long idx(int N, const int* x) {
    return x[0] + (long long)N*(x[1] + (long long)N*(x[2] + (long long)N*x[3])); }
__device__ __forceinline__ void coords(int N, long long s, int* x) {
    #pragma unroll
    for (int d=0; d<4; ++d) { x[d] = (int)(s % N); s /= N; } }
__device__ __forceinline__ long long hop(int N, const int* x, int mu, int d) {   // x + d e_mu, d >= -1
    int y[4] = {x[0], x[1], x[2], x[3]}; y[mu] = (y[mu] + d + N) % N; return idx(N, y); }
__device__ __forceinline__ long long hop2(int N, const int* x, int mu, int nu) {  // x + e_mu - e_nu
    int y[4] = {x[0], x[1], x[2], x[3]}; y[mu] = (y[mu]+1) % N; y[nu] = (y[nu]+N-1) % N; return idx(N, y); }

// Links: spatial direction mu<3 of replica r at U[((4r+mu)V + s)*9]; temporal links at
// T[rr*ts + s*9]. Outer: T = U + 3V*9, ts = 4V*9, rr = r. Inner: T = AB, ts = V*9, rr in [0,2R).
struct Field {
    double2* U; double2* T; long long V, ts; int r, rr;
    __device__ __forceinline__ double2* p(int mu, long long s) const {
        return mu < 3 ? U + ((4LL*r + mu)*V + s)*9 : T + rr*ts + s*9; }
};

// Full-warp sum, then one atomicAdd per warp. Every lane of the warp must call it.
__device__ __forceinline__ void wsum(double* out, double v) {
    #pragma unroll
    for (int o=16; o>0; o>>=1) v += __shfl_down_sync(0xffffffffu, v, o);
    if ((threadIdx.x & 31) == 0) atomicAdd(out, v); }
"""

CUDA_RNG = r"""
// Philox4x32-10 (Salmon et al. 2011), Random123 round and key schedule.
__device__ __forceinline__ uint4 philox(uint4 c, uint2 k) {
    #pragma unroll
    for (int i=0; i<10; ++i) {
        u32 hi0 = __umulhi(0xD2511F53u, c.x), lo0 = 0xD2511F53u*c.x;
        u32 hi1 = __umulhi(0xCD9E8D57u, c.z), lo1 = 0xCD9E8D57u*c.z;
        c = make_uint4(hi1^c.y^k.x, lo1, hi0^c.w^k.y, lo0);
        k.x += 0x9E3779B9u; k.y += 0xBB67AE85u; }
    return c; }

struct Rng { uint4 c; uint2 k; double buf; int have; };
__device__ __forceinline__ Rng rng_init(u64 seed, u32 link, u32 rep, u32 call) {
    Rng g; g.c = make_uint4(0u, link, rep, call);
    g.k = make_uint2((u32)seed, (u32)(seed >> 32)); g.have = 0; g.buf = 0.; return g; }
// Uniform in the open interval (0,1) with 53 random bits; counter c.x counts draws.
__device__ __forceinline__ double uni(Rng& g) {
    const double t53 = 1.0/9007199254740992.0;
    if (g.have) { g.have = 0; return g.buf; }
    uint4 o = philox(g.c, g.k); g.c.x++;
    g.buf = ((o.z >> 5)*67108864.0 + (o.w >> 6) + 0.5)*t53; g.have = 1;
    return ((o.x >> 5)*67108864.0 + (o.y >> 6) + 0.5)*t53; }

extern "C" __global__ void philox_kat(const u32* in, u32* out, int n) {
    int i = threadIdx.x; if (i >= n) return;
    uint4 c = make_uint4(in[6*i], in[6*i+1], in[6*i+2], in[6*i+3]);
    uint4 o = philox(c, make_uint2(in[6*i+4], in[6*i+5]));
    out[4*i] = o.x; out[4*i+1] = o.y; out[4*i+2] = o.z; out[4*i+3] = o.w; }

// Exact sample of x in SU(2) ~ sqrt(1-x0^2) exp(al x0) dx0 x uniform direction.
// al >= 1: Kennedy-Pendleton; al < 1: Haar proposal with exp(al(x0-1)) acceptance.
// Returns false after MAXTRY rejections; the caller then keeps the old element, which is
// exact too, because the failure probability depends only on al, a coset invariant.
__device__ bool su2_sample(double al, Rng& g, double2& xa, double2& xb, u32& tries) {
    double x0 = 1., ss = 0.; bool ok = false;
    for (int t=0; t<MAXTRY && !ok; ++t) {
        ++tries;
        if (al >= 1.) {
            double u1 = uni(g), u2 = uni(g), u3 = uni(g), u4 = uni(g);
            double c = cospi(2.*u2);
            double l2 = -(log(u1) + c*c*log(u3))/(2.*al);
            if (u4*u4 <= 1. - l2) { x0 = 1. - 2.*l2; ss = 4.*l2*(1. - l2); ok = true; }
        } else {
            double y = 2.*uni(g) - 1., s2 = (1. - y)*(1. + y);
            if (uni(g) <= sqrt(s2)*exp(al*(y - 1.))) { x0 = y; ss = s2; ok = true; }
        }
    }
    if (!ok) return false;
    double ct = 2.*uni(g) - 1., st_ = sqrt((1. - ct)*(1. + ct)), sp, cp;
    sincospi(2.*uni(g), &sp, &cp);
    double xr = sqrt(ss);
    xa = make_double2(x0, xr*ct);            // x0 + i x3
    xb = make_double2(xr*st_*sp, xr*st_*cp); // x2 + i x1
    return true; }

// Kernel test: n samples at fixed al; out += (sum x0, sum x0^2, sum |x|^2-1, tries, failures).
extern "C" __global__ void sampler(double al, long long n, u64 seed, double* out) {
    long long i = blockIdx.x*(long long)blockDim.x + threadIdx.x;
    double s1 = 0., s2 = 0., s3 = 0., nt = 0., nf = 0.;
    for (; i < n; i += (long long)blockDim.x*gridDim.x) {
        Rng g = rng_init(seed, (u32)i, (u32)(i >> 32), 0xFFFFFFFFu);
        double2 a, b; u32 tries = 0;
        if (su2_sample(al, g, a, b, tries)) {
            s1 += a.x; s2 += a.x*a.x; s3 += a.x*a.x + a.y*a.y + b.x*b.x + b.y*b.y - 1.;
        } else nf += 1.;
        nt += tries; }
    wsum(out, s1); wsum(out+1, s2); wsum(out+2, s3); wsum(out+3, nt); wsum(out+4, nf); }
"""

CUDA_UPDATE = r"""
// One Cabibbo-Marinari subgroup step on rows (i,j). W = U*Sigma with weight exp(beta/3 Re tr W).
// SU(2) elements are (a,b) = [[a, b], [-conj b, conj a]]. The quaternion part of the 2x2
// block of W is k*s; heatbath r = x s^dag with x ~ exp(2 beta k x0/3); overrelaxation r = s^dag s^dag.
__device__ __forceinline__ void subgroup(M3& U, M3& W, int i, int j, double beta, int over,
                                         Rng& g, u32& tries, u32& fails) {
    double2 w00 = W.e[4*i], w01 = W.e[3*i+j], w10 = W.e[3*j+i], w11 = W.e[4*j];
    double2 a = cscale(cadd(w00, cconj(w11)), .5);
    double2 b = cscale(cadd(w01, cscale(cconj(w10), -1.)), .5);
    double k = sqrt(a.x*a.x + a.y*a.y + b.x*b.x + b.y*b.y);
    if (!(k > 1e-300)) return;
    a = cscale(a, 1./k); b = cscale(b, 1./k);
    double2 ra, rb;
    if (over) {
        ra = make_double2(a.x*a.x - a.y*a.y - b.x*b.x - b.y*b.y, -2.*a.x*a.y);  // conj(a)^2 - |b|^2
        rb = cscale(b, -2.*a.x);                                                 // -2 Re(a) b
    } else {
        double2 xa, xb;
        if (!su2_sample(2.*beta*k/3., g, xa, xb, tries)) { ++fails; return; }
        ra = cadd(cmulc(xa, a), cmulc(xb, b));                // xa conj(a) + xb conj(b)
        rb = cadd(cmul(xb, a), cscale(cmul(xa, b), -1.));     // xb a - xa b
    }
    #pragma unroll
    for (int c=0; c<3; ++c) {
        double2 ui = U.e[3*i+c], uj = U.e[3*j+c];
        U.e[3*i+c] = cadd(cmul(ra, ui), cmul(rb, uj));
        U.e[3*j+c] = cadd(cscale(ccmul(rb, ui), -1.), ccmul(ra, uj));
        double2 vi = W.e[3*i+c], vj = W.e[3*j+c];
        W.e[3*i+c] = cadd(cmul(ra, vi), cmul(rb, vj));
        W.e[3*j+c] = cadd(cscale(ccmul(rb, vi), -1.), ccmul(ra, vj)); }
}

// Update all links of direction mu and site parity `parity` (heatbath if over == 0, else
// overrelaxation). Grid (ceil(V/2 / block), Rtot); blockIdx.y = rr, spatial replica r = rr % rmod.
// Reads the six staples of each link (spatial links from U, temporal from T), writes only
// the updated link itself (in U for mu < 3, in T for mu == 3). stats += (tries, samples, failures).
extern "C" __global__ void update(double2* U, double2* T, long long ts, int rmod, int N, int mu,
                                  int parity, double beta, int over, u64 seed, u32 call,
                                  u32 stream, u64* stats) {
    long long V = (long long)N*N*N*N;
    long long h = blockIdx.x*(long long)blockDim.x + threadIdx.x;
    u32 tries = 0, fails = 0, samples = 0;
    if (h < V/2) {
        int rr = blockIdx.y, half = N/2, x[4];
        Field f = {U, T, V, ts, rr % rmod, rr};
        long long q = h/half;
        x[1] = (int)(q % N); q /= N; x[2] = (int)(q % N); x[3] = (int)(q/N);
        x[0] = 2*(int)(h % half) + ((x[1] + x[2] + x[3] + parity) & 1);
        long long s = idx(N, x);
        M3 S;
        #pragma unroll
        for (int k=0; k<9; ++k) S.e[k] = make_double2(0., 0.);
        for (int nu=0; nu<4; ++nu) {
            if (nu == mu) continue;
            long long xm = hop(N, x, nu, -1);
            M3 a = mul_nd(ld(f.p(nu, hop(N, x, mu, 1))), ld(f.p(mu, hop(N, x, nu, 1))));
            a = mul_nd(a, ld(f.p(nu, s)));                                   // U_nu(x+mu) U_mu(x+nu)^dag U_nu(x)^dag
            M3 b = mul(ld(f.p(mu, xm)), ld(f.p(nu, hop2(N, x, mu, nu))));
            b = mul_dn(b, ld(f.p(nu, xm)));                                  // U_nu(x+mu-nu)^dag U_mu(x-nu)^dag U_nu(x-nu)
            #pragma unroll
            for (int k=0; k<9; ++k) S.e[k] = cadd(S.e[k], cadd(a.e[k], b.e[k]));
        }
        M3 L = ld(f.p(mu, s));
        M3 W = mul(L, S);
        Rng g = rng_init(seed, (u32)(mu*V + s), (u32)rr | (stream << 24), call);
        subgroup(L, W, 0, 1, beta, over, g, tries, fails);
        subgroup(L, W, 1, 2, beta, over, g, tries, fails);
        subgroup(L, W, 0, 2, beta, over, g, tries, fails);
        st(f.p(mu, s), L);
        samples = over ? 0 : 3;
    }
    if (!over) {
        double v[3] = {(double)tries, (double)samples, (double)fails};
        #pragma unroll
        for (int k=0; k<3; ++k) {
            double w = v[k];
            for (int o=16; o>0; o>>=1) w += __shfl_down_sync(0xffffffffu, w, o);
            if ((threadIdx.x & 31) == 0 && w > 0) atomicAdd(stats + k, (u64)w); }
    }
}

// Re-project n matrices onto SU(3): Gram-Schmidt rows 0,1; row 2 = conj(row0 x row1).
extern "C" __global__ void project(double2* p, long long n) {
    for (long long m = blockIdx.x*(long long)blockDim.x + threadIdx.x; m < n;
         m += (long long)blockDim.x*gridDim.x) {
        M3 u = ld(p + 9*m);
        double nr = 0.;
        for (int c=0; c<3; ++c) nr += u.e[c].x*u.e[c].x + u.e[c].y*u.e[c].y;
        nr = rsqrt(nr);
        for (int c=0; c<3; ++c) u.e[c] = cscale(u.e[c], nr);
        double2 d = make_double2(0., 0.);
        for (int c=0; c<3; ++c) d = cadd(d, ccmul(u.e[c], u.e[3+c]));
        for (int c=0; c<3; ++c) u.e[3+c] = cadd(u.e[3+c], cscale(cmul(d, u.e[c]), -1.));
        nr = 0.;
        for (int c=0; c<3; ++c) nr += u.e[3+c].x*u.e[3+c].x + u.e[3+c].y*u.e[3+c].y;
        nr = rsqrt(nr);
        for (int c=0; c<3; ++c) u.e[3+c] = cscale(u.e[3+c], nr);
        for (int c=0; c<3; ++c) {
            int c1 = (c+1) % 3, c2 = (c+2) % 3;
            u.e[6+c] = cconj(cadd(cmul(u.e[c1], u.e[3+c2]), cscale(cmul(u.e[c2], u.e[3+c1]), -1.))); }
        st(p + 9*m, u);
    }
}
"""

CUDA_MEASURE = r"""
// Mean plaquettes. Grid (bx, Rtot), r = rr % rmod; links as in Field. out[rr*6+0] += spatial
// (planes 01,02,12), out[rr*6+1] += temporal (03,13,23), each normalized by 3V.
extern "C" __global__ void plaquettes(double2* U, double2* T, long long ts, int rmod, int N, double* out) {
    long long V = (long long)N*N*N*N;
    int rr = blockIdx.y; Field f = {U, T, V, ts, rr % rmod, rr};
    double ps = 0., pt = 0.;
    for (long long s = blockIdx.x*(long long)blockDim.x + threadIdx.x; s < V;
         s += (long long)blockDim.x*gridDim.x) {
        int x[4]; coords(N, s, x);
        for (int mu=0; mu<4; ++mu)
            for (int nu=mu+1; nu<4; ++nu) {
                M3 a = mul(ld(f.p(mu, s)), ld(f.p(nu, hop(N, x, mu, 1))));
                M3 b = mul(ld(f.p(nu, s)), ld(f.p(mu, hop(N, x, nu, 1))));
                double p = retr_nd(a, b)/3.;
                if (nu == 3) pt += p; else ps += p; }
    }
    wsum(out + rr*6, ps/(3.*V)); wsum(out + rr*6 + 1, pt/(3.*V)); }

// |tr P_mu|/3 averaged over the N^3 lines of each direction mu. Grid (bx, R).
// Writes out[r*6 + 2 + mu].
extern "C" __global__ void polyakov(const double2* U, int N, double* out) {
    long long V = (long long)N*N*N*N, N3 = (long long)N*N*N;
    int r = blockIdx.y; double acc[4] = {0., 0., 0., 0.};
    for (long long l = blockIdx.x*(long long)blockDim.x + threadIdx.x; l < 4*N3;
         l += (long long)blockDim.x*gridDim.x) {
        int mu = (int)(l/N3), x[4]; long long m = l % N3;
        for (int d=0; d<4; ++d) { if (d == mu) { x[d] = 0; continue; } x[d] = (int)(m % N); m /= N; }
        M3 P = ld(U + ((4LL*r + mu)*V + idx(N, x))*9);
        for (int k=1; k<N; ++k) { x[mu] = k; P = mul(P, ld(U + ((4LL*r + mu)*V + idx(N, x))*9)); }
        double2 t = trace(P);
        acc[mu] += sqrt(t.x*t.x + t.y*t.y)/3.;
    }
    for (int mu=0; mu<4; ++mu) wsum(out + r*6 + 2 + mu, acc[mu]/N3); }

// Electric plaquettes of copies A = AB[r], B = AB[R+r] against the outer spatial links.
// Y = beta(1 - P), P = Re tr[V(x) U_i(x+t) V(x+i)^dag U_i(x)^dag]/3. Grid (bx, R).
// out[r*5 + (0..4)] += mean of (YA, YB, YA^2, YB^2, YA YB) over the 3V plaquettes.
extern "C" __global__ void electric(const double2* U, const double2* AB, int R, int N, double beta, double* out) {
    long long V = (long long)N*N*N*N;
    int r = blockIdx.y; double m[5] = {0., 0., 0., 0., 0.};
    const double2* A = AB + (long long)r*V*9; const double2* B = AB + (long long)(R + r)*V*9;
    for (long long s = blockIdx.x*(long long)blockDim.x + threadIdx.x; s < V;
         s += (long long)blockDim.x*gridDim.x) {
        int x[4]; coords(N, s, x);
        long long st_ = hop(N, x, 3, 1);
        for (int i=0; i<3; ++i) {
            long long si = hop(N, x, i, 1);
            M3 ut = ld(U + ((4LL*r + i)*V + st_)*9), u0 = ld(U + ((4LL*r + i)*V + s)*9);
            double ya = beta*(1. - retr_nd(mul(ld(A + s*9), ut), mul(u0, ld(A + si*9)))/3.);
            double yb = beta*(1. - retr_nd(mul(ld(B + s*9), ut), mul(u0, ld(B + si*9)))/3.);
            m[0] += ya; m[1] += yb; m[2] += ya*ya; m[3] += yb*yb; m[4] += ya*yb; }
    }
    for (int k=0; k<5; ++k) wsum(out + r*5 + k, m[k]/(3.*V)); }

// Step L of the line overlap: g(x,t) <- V_A(x,t+L-1)^dag g(x,t) V_B(x,t+L-1), so that
// g = W_A,L^dag W_B,L; tau = tr g. Reads AB, updates G in place, writes tau.
// Grid (bx, R). adj[r*N + L-1] += mean over sites of (|tau|^2 - 1)/8.
extern "C" __global__ void line_step(const double2* AB, double2* G, double2* tau, int R, int N, int L, double* adj) {
    long long V = (long long)N*N*N*N, N3 = (long long)N*N*N;
    int r = blockIdx.y; double acc = 0.;
    for (long long s = blockIdx.x*(long long)blockDim.x + threadIdx.x; s < V;
         s += (long long)blockDim.x*gridDim.x) {
        long long s2 = s % N3 + ((s/N3 + L - 1) % N)*N3;
        M3 va = ld(AB + ((long long)r*V + s2)*9), vb = ld(AB + ((long long)(R + r)*V + s2)*9);
        double2* gp = G + ((long long)r*V + s)*9;
        M3 g = mul(mul_dn(va, ld(gp)), vb);
        st(gp, g);
        double2 t = trace(g);
        tau[(long long)r*V + s] = t;
        acc += (t.x*t.x + t.y*t.y - 1.)/8.;
    }
    wsum(adj + r*N + L - 1, acc/V); }

// pair[r][L-1][d] += mean over sites and i=0,1,2 of Re(tau(x) conj tau(x + d e_i))/9, d = 0..N/2.
#define MAXD 65
extern "C" __global__ void pairs(const double2* tau, int N, int L, double* pair) {
    long long V = (long long)N*N*N*N;
    int r = blockIdx.y, nd = N/2 + 1; double acc[MAXD];
    for (int d=0; d<nd; ++d) acc[d] = 0.;
    const double2* t = tau + (long long)r*V;
    for (long long s = blockIdx.x*(long long)blockDim.x + threadIdx.x; s < V;
         s += (long long)blockDim.x*gridDim.x) {
        int x[4]; coords(N, s, x);
        double2 z = t[s];
        for (int d=0; d<nd; ++d)
            for (int i=0; i<3; ++i) { double2 w = t[hop(N, x, i, d)]; acc[d] += z.x*w.x + z.y*w.y; }
    }
    for (int d=0; d<nd; ++d) wsum(pair + ((long long)r*N + L - 1)*nd + d, acc[d]/(27.*V)); }

__device__ __forceinline__ double2 trace_nd(const M3& a, const M3& b) {   // tr(a b^dag)
    double2 s = make_double2(0., 0.);
    #pragma unroll
    for (int k=0; k<9; ++k) s = cadd(s, cmulc(a.e[k], b.e[k]));
    return s; }

// One-layer loop overlap. g(x,t) = V_A(x,t)^dag V_B(x,t); for spatial i and d = 1..N/2 the
// upper transport S = U_i(x,t+1) U_i(x+e_i,t+1) ... U_i(x+(d-1)e_i,t+1) and
// h = g(x,t) S g(x+d e_i,t)^dag S^dag, so tr h = tr(Loop_A^dag Loop_B) for the d x 1 loop
// with temporal sides. Grid (bx, R). loopf[r*N/2 + d-1] += mean of Re tr h/3,
// loopa[r*N/2 + d-1] += mean of (|tr h|^2 - 1)/8, means over sites and i = 0,1,2.
extern "C" __global__ void loops(const double2* U, const double2* AB, int R, int N,
                                 double* loopf, double* loopa) {
    long long V = (long long)N*N*N*N;
    int r = blockIdx.y, nh = N/2; double af[MAXD], aa[MAXD];
    for (int d=0; d<nh; ++d) { af[d] = 0.; aa[d] = 0.; }
    const double2* A = AB + (long long)r*V*9; const double2* B = AB + (long long)(R + r)*V*9;
    for (long long s = blockIdx.x*(long long)blockDim.x + threadIdx.x; s < V;
         s += (long long)blockDim.x*gridDim.x) {
        int x[4]; coords(N, s, x);
        int y[4] = {x[0], x[1], x[2], (x[3] + 1) % N};                  // upper slice
        M3 g = mul_dn(ld(A + s*9), ld(B + s*9));
        for (int i=0; i<3; ++i) {
            const double2* Ui = U + (4LL*r + i)*V*9;
            M3 S = ld(Ui + idx(N, y)*9);
            for (int d=1; d<=nh; ++d) {
                if (d > 1) S = mul(S, ld(Ui + hop(N, y, i, d - 1)*9));
                long long sf = hop(N, x, i, d);
                M3 gf = mul_dn(ld(A + sf*9), ld(B + sf*9));
                double2 t = trace_nd(mul(g, mul_nd(S, gf)), S);
                af[d-1] += t.x/3.; aa[d-1] += (t.x*t.x + t.y*t.y - 1.)/8.; }
        }
    }
    for (int d=0; d<nh; ++d) {
        wsum(loopf + r*nh + d, af[d]/(3.*V)); wsum(loopa + r*nh + d, aa[d]/(3.*V)); } }
"""

BLOCK = 128


def load_cupy():
    try:
        import cupy
        cupy.cuda.runtime.getDeviceCount()
        cupy.zeros(1).sum()
    except Exception as exc:  # no CuPy, no driver or no device
        sys.exit(f"line_lifetime.py needs CuPy and a working CUDA GPU: {exc}")
    return cupy


cp = None
K = {}


def init():
    global cp
    cp = load_cupy()
    mod = cp.RawModule(code=CUDA_COMMON + CUDA_RNG + CUDA_UPDATE + CUDA_MEASURE,
                       options=("--std=c++14",))
    for name in ("philox_kat", "sampler", "update", "project", "plaquettes",
                 "polyakov", "electric", "line_step", "pairs", "loops"):
        K[name] = mod.get_function(name)
    props = cp.cuda.runtime.getDeviceProperties(0)
    return props["name"].decode()


def i32(v): return np.int32(v)
def i64(v): return np.int64(v)


class Lattice:
    """R replicas of an N^4 SU(3) configuration plus the inner copies A, B."""

    def __init__(self, side, beta, replicas, seed, nor=3):
        if side % 2 or not 4 <= side <= 128:
            sys.exit("--side must be even and between 4 and 128")
        self.N, self.beta, self.R, self.nor = side, float(beta), replicas, nor
        self.seed = np.uint64(seed % 2**64)
        self.V = side**4
        if 2 * replicas >= 2**24:
            sys.exit("too many replicas")
        self.U = cp.zeros((replicas, 4, self.V, 3, 3), dtype=cp.complex128)
        self.U[...] = cp.eye(3)
        self.AB = self.G = self.tau = None
        self.call = 0
        self.sweeps = self.inner_sweeps = 0
        self.stats = cp.zeros(3, dtype=cp.uint64)
        self.timer = {"outer": 0., "inner": 0., "measure": 0.}

    def _update(self, T, ts, rtot, mu, parity, over, stream):
        if self.call >= 2**32:
            sys.exit("launch counter exhausted")
        grid = ((self.V // 2 + BLOCK - 1) // BLOCK, rtot)
        K["update"](grid, (BLOCK,), (self.U, T, i64(ts), i32(self.R), i32(self.N), i32(mu),
                                     i32(parity), np.float64(self.beta), i32(over), self.seed,
                                     np.uint32(self.call), np.uint32(stream), self.stats))
        self.call += 1

    def project(self, a):
        n = a.size // 9
        K["project"]((min((n + 255) // 256, 4096),), (256,), (a, i64(n)))

    def sweep(self, n=1):
        """n outer sweeps; each = heatbath pass + nor overrelaxation passes over all links."""
        t0 = time.perf_counter()
        T, ts = self.U[:, 3], 4 * self.V * 9
        for _ in range(n):
            for over in [0] + [1] * self.nor:
                for mu in range(4):
                    for p in (0, 1):
                        self._update(T, ts, self.R, mu, p, over, 0)
            self.sweeps += 1
            if self.sweeps % 20 == 0:
                self.project(self.U)
        cp.cuda.Stream.null.synchronize()
        self.timer["outer"] += time.perf_counter() - t0

    def start_inner(self):
        """Project the outer links, then set A = B = outer temporal links."""
        self.project(self.U)
        if self.AB is None:
            self.AB = cp.empty((2, self.R, self.V, 3, 3), dtype=cp.complex128)
        self.AB[0] = self.U[:, 3]
        self.AB[1] = self.U[:, 3]

    def inner(self, k):
        """k inner sweeps of A and B: direction-3 heatbath + nor overrelaxation, both parities."""
        t0 = time.perf_counter()
        for j in range(k):
            for over in [0] + [1] * self.nor:
                for p in (0, 1):
                    self._update(self.AB, self.V * 9, 2 * self.R, 3, p, over, 1)
            if (j + 1) % 20 == 0:
                self.project(self.AB)
        self.project(self.AB)
        self.inner_sweeps += k
        cp.cuda.Stream.null.synchronize()
        self.timer["inner"] += time.perf_counter() - t0

    def grid(self, n):
        return (min((n + BLOCK - 1) // BLOCK, 256), self.R)

    def plaquettes(self, temporal=None):
        """(Rtot, 6) array; columns 0,1 = spatial, temporal plaquette. temporal=AB uses A, B."""
        if temporal is None:
            T, ts, rtot = self.U[:, 3], 4 * self.V * 9, self.R
        else:
            T, ts, rtot = temporal, self.V * 9, 2 * self.R
        out = cp.zeros((rtot, 6))
        K["plaquettes"]((self.grid(self.V)[0], rtot), (BLOCK,),
                        (self.U, T, i64(ts), i32(self.R), i32(self.N), out))
        return out

    def measure(self, acc, pairs=True):
        """Add one measurement of all observables on (U, A, B) to the accumulators."""
        t0 = time.perf_counter()
        N, V, R = self.N, self.V, self.R
        acc["diag"] += self.plaquettes()
        K["polyakov"](self.grid(4 * N**3), (BLOCK,), (self.U, i32(N), acc["diag"]))
        K["electric"](self.grid(V), (BLOCK,), (self.U, self.AB, i32(R), i32(N),
                                               np.float64(self.beta), acc["moments"]))
        K["loops"](self.grid(V), (BLOCK,), (self.U, self.AB, i32(R), i32(N),
                                            acc["loopf"], acc["loopa"]))
        if self.G is None:
            self.G = cp.empty((R, V, 3, 3), dtype=cp.complex128)
            self.tau = cp.empty((R, V), dtype=cp.complex128)
        self.G[...] = cp.eye(3)
        for L in range(1, N + 1):
            K["line_step"](self.grid(V), (BLOCK,), (self.AB, self.G, self.tau, i32(R), i32(N),
                                                    i32(L), acc["adj"]))
            if pairs:
                K["pairs"](self.grid(V), (BLOCK,), (self.tau, i32(N), i32(L), acc["pair"]))
        acc["count"] += 1
        cp.cuda.Stream.null.synchronize()
        self.timer["measure"] += time.perf_counter() - t0

    def heatbath_stats(self):
        tries, samples, fails = (int(v) for v in self.stats.get())
        return {"tries_per_sample": tries / max(samples, 1), "samples": samples,
                "failures": fails}


def accumulators(R, N):
    return {"adj": cp.zeros((R, N)), "pair": cp.zeros((R, N, N // 2 + 1)),
            "moments": cp.zeros((R, 5)), "diag": cp.zeros((R, 6)),
            "loopf": cp.zeros((R, N // 2)), "loopa": cp.zeros((R, N // 2)), "count": 0}


def host(acc):
    return {k: (v.get() if hasattr(v, "get") else v) for k, v in acc.items()}


def stat(x):
    """Mean and standard error over the first axis."""
    x = np.asarray(x, dtype=float)
    err = x.std(axis=0, ddof=1) / np.sqrt(len(x)) if len(x) > 1 else np.full(x.shape[1:], np.nan)
    return x.mean(axis=0), err


def ratio(m):
    """(mean YA YB - mean YA mean YB) / var Y from the five moments (last axis)."""
    var = .5 * (m[..., 2] - m[..., 0]**2 + m[..., 3] - m[..., 1]**2)
    return (m[..., 4] - m[..., 0] * m[..., 1]) / var


def random_su3(rng, shape):
    z = rng.normal(size=shape + (3, 3)) + 1j * rng.normal(size=shape + (3, 3))
    q, r = np.linalg.qr(z)
    q = q * (np.diagonal(r, axis1=-2, axis2=-1) / np.abs(np.diagonal(r, axis1=-2, axis2=-1)))[..., None, :]
    return q / np.linalg.det(q)[..., None, None] ** (1 / 3)


def gauge_transform(lat, rng):
    """U_mu(x) -> O(x) U_mu(x) O(x+mu)^dag on the outer links and on A, B."""
    N, R = lat.N, lat.R
    om = cp.asarray(random_su3(rng, (R,) + (N,) * 4))       # axes (r, x3, x2, x1, x0)
    U = lat.U.reshape((R, 4) + (N,) * 4 + (3, 3))
    for mu in range(4):
        right = cp.roll(om, -1, axis=4 - mu).conj().swapaxes(-1, -2)
        U[:, mu] = om @ U[:, mu] @ right
    AB = lat.AB.reshape((2, R) + (N,) * 4 + (3, 3))
    AB[...] = om[None] @ AB @ cp.roll(om, -1, axis=1).conj().swapaxes(-1, -2)[None]


def loops_numpy(U, AB, N):
    """CPU reference for the loops kernel from host arrays U (R,4,V,3,3), AB (2,R,V,3,3).

    Returns (loopf, loopa), each R x N/2. Lattice axes after reshape: (x3, x2, x1, x0)."""
    R = U.shape[0]
    U = U.reshape((R, 4) + (N,) * 4 + (3, 3))
    AB = AB.reshape((2, R) + (N,) * 4 + (3, 3))
    dag = lambda m: m.conj().swapaxes(-1, -2)
    g = dag(AB[0]) @ AB[1]                                  # (R, x3, x2, x1, x0, 3, 3)
    f, a = np.zeros((R, N // 2)), np.zeros((R, N // 2))
    for i in range(3):
        ax = 4 - i                                          # lattice axis of x_i in g
        up = np.roll(U[:, i], -1, axis=1)                   # U_i(x, t+1)
        S = np.broadcast_to(np.eye(3), g.shape).copy()
        for d in range(1, N // 2 + 1):
            S = S @ np.roll(up, -(d - 1), axis=ax)
            t = np.trace(g @ S @ dag(np.roll(g, -d, axis=ax)) @ dag(S), axis1=-2, axis2=-1)
            f[:, d - 1] += t.real.reshape(R, -1).mean(axis=1) / 9
            a[:, d - 1] += ((np.abs(t)**2 - 1) / 8).reshape(R, -1).mean(axis=1) / 3
    return f, a


# ---------------------------------------------------------------------------- self-test

def require(ok, what):
    if not ok:
        raise ArithmeticError(what)


def sampler_moments(al, n=200001):
    th = np.linspace(0, np.pi, n)
    w = np.sin(th)**2 * np.exp(al * (np.cos(th) - 1))
    x = np.cos(th)
    z = np.trapezoid(w, th)
    return [np.trapezoid(w * x**j, th) / z for j in (1, 2, 4)]


def check():
    t_start = time.perf_counter()
    print("Device", init(), "CuPy", cp.__version__, "NumPy", np.__version__)
    # 1. Philox known-answer vectors (Random123 kat_vectors, philox4x32_10).
    kat = np.array([[0, 0, 0, 0, 0, 0], [0xffffffff] * 6,
                    [0x243f6a88, 0x85a308d3, 0x13198a2e, 0x03707344, 0xa4093822, 0x299f31d0]],
                   dtype=np.uint32)
    want = np.array([[0x6627e8d5, 0xe169c58d, 0xbc57ac4c, 0x9b00dbd8],
                     [0x408f276d, 0x41c83b0e, 0xa20bc7c6, 0x6d5451fd],
                     [0xd16cfe09, 0x94fdcceb, 0x5001e420, 0x24126ea1]], dtype=np.uint32)
    out = cp.zeros(12, dtype=cp.uint32)
    K["philox_kat"]((1,), (32,), (cp.asarray(kat), out, i32(3)))
    require(np.array_equal(out.get().reshape(3, 4), want), "Philox4x32-10 known answers")
    print("philox4x32-10 known-answer vectors: ok")

    # 2. SU(2) sampler: first two moments of x0 against quadrature, both branches.
    n = 1 << 21
    for al in (0.3, 0.99, 1.0, 3.0, 12.0, 64.0, 200.0):
        acc = cp.zeros(5)
        K["sampler"]((512,), (BLOCK,), (np.float64(al), i64(n), np.uint64(7 + int(al * 100)), acc))
        s1, s2, s3, nt, nf = acc.get()
        m1, m2, m4 = sampler_moments(al)
        z1 = (s1 / n - m1) / np.sqrt((m2 - m1**2) / n)
        z2 = (s2 / n - m2) / np.sqrt((m4 - m2**2) / n)
        print(f"sampler alpha={al:6.2f}: <x0>={s1/n:.7f} exact {m1:.7f} z={z1:+.2f},{z2:+.2f}  "
              f"tries/sample {nt/n:.3f}")
        require(nf == 0 and abs(s3) < 1e-9 * n, "sampler failures or norm")
        require(abs(z1) < 5 and abs(z2) < 5, f"SU(2) sampler biased at alpha={al}")

    # 3. Overrelaxation is microcanonical; links stay in SU(3).
    lat = Lattice(8, 6.0, 4, 11)
    lat.nor = 0
    lat.sweep(10)
    before = lat.plaquettes()[:, :2].sum(axis=1)
    for mu in range(4):
        for p in (0, 1):
            lat._update(lat.U[:, 3], 4 * lat.V * 9, lat.R, mu, p, 1, 0)
    after = lat.plaquettes()[:, :2].sum(axis=1)
    dS = float(cp.max(cp.abs(after - before)))
    require(dS < 1e-12, "overrelaxation changed the action")
    print(f"overrelaxation pass: max |delta P| = {dS:.2e}")

    # 4. beta = 6 on 12^4: plaquette, conditional invariance, exact limits, gauge covariance.
    # 12^4 rather than 8^4: at 8^4 the finite-volume shift of the plaquette is +5.5e-4,
    # at 12^4 it is +1.0e-4 and at 16^4 it is below 2e-5 (measured with this program).
    R, N = 16, 12
    lat = Lattice(N, 6.0, R, 2026)
    lat.sweep(150)
    unit = lat.U.reshape(-1, 3, 3)
    dev = float(cp.max(cp.abs(unit @ unit.conj().swapaxes(1, 2) - cp.eye(3))))
    det = float(cp.max(cp.abs(cp.linalg.det(unit) - 1)))
    require(dev < 1e-12 and det < 1e-12, "links left SU(3)")
    plaq, diff = [], []
    acc0 = accumulators(R, N)
    for m in range(30):
        lat.sweep(2)
        lat.start_inner()
        spatial = lat.U[:, :3].copy()
        if m == 0:  # k = 0: A = B = outer
            lat.measure(acc0)
        lat.inner(4)
        require(bool(cp.array_equal(spatial, lat.U[:, :3])), "inner sweeps changed spatial links")
        outer = lat.plaquettes()
        inner = lat.plaquettes(lat.AB)
        plaq.append(outer[:, :2].mean(axis=1).get())
        diff.append((inner[:, 1].reshape(2, R).mean(axis=0) - outer[:, 1]).get())
    plaq, diff = np.array(plaq).mean(axis=0), np.array(diff).mean(axis=0)
    p, ep = stat(plaq)
    d, ed = stat(diff)
    print(f"beta=6 12^4 plaquette {p:.5f}({ep*1e5:.0f}) [infinite volume 0.59368]")
    print(f"inner minus outer temporal plaquette {d:+.2e} +- {ed:.1e}; spatial links bit-identical")
    require(abs(p - 0.59368) < 5 * ep + 2e-4, "beta=6 plaquette")
    require(abs(d) < 5 * ed + 1e-5, "inner chain moved the temporal plaquette")
    a0 = host(acc0)
    require(np.max(np.abs(a0["adj"] - 1)) < 1e-12, "adj at k=0")
    dl0 = max(np.max(np.abs(a0["loopf"] - 1)), np.max(np.abs(a0["loopa"] - 1)))
    require(dl0 < 1e-12, "loopf, loopa at k=0")
    m0 = a0["moments"]
    require(np.allclose(m0[:, 0], m0[:, 1], rtol=0, atol=1e-12)
            and np.allclose(ratio(m0), 1, atol=1e-9), "moments at k=0")
    acc1 = accumulators(R, N)
    lat.measure(acc1)
    a1 = host(acc1)
    for a in (a0, a1):
        require(np.max(np.abs(a["pair"][:, :, 0] - (1 + 8 * a["adj"]) / 9)) < 1e-12,
                "pair[L][0] = (1 + 8 adj[L])/9")
    print(f"k=0: max|adj-1| = {np.max(np.abs(a0['adj']-1)):.1e}, max|loop-1| = {dl0:.1e}; "
          f"pair[L][0] identity holds; after 4 inner sweeps adj[1] = {a1['adj'][:, 0].mean():.4f}")
    gauge_transform(lat, np.random.default_rng(5))
    acc2 = accumulators(R, N)
    lat.measure(acc2)
    a2 = host(acc2)
    worst = 0.
    for key in ("adj", "pair", "moments", "diag", "loopf", "loopa"):
        rel = np.max(np.abs(a2[key] - a1[key])) / np.max(np.abs(a1[key]))
        worst = max(worst, rel)
    require(worst < 1e-10, "measurements are not gauge invariant")
    print(f"random gauge transformation: max relative change {worst:.1e}")

    # 4b. Loop overlap against an independent NumPy computation on 6^4.
    lat = Lattice(6, 6.0, 2, 77)
    lat.sweep(20)
    lat.start_inner()
    lat.inner(3)
    acc3 = accumulators(2, 6)
    lat.measure(acc3)
    a3 = host(acc3)
    f, a = loops_numpy(lat.U.get(), lat.AB.get(), 6)
    dl = max(np.max(np.abs(a3["loopf"] - f)), np.max(np.abs(a3["loopa"] - a)))
    require(dl < 1e-12, "loops kernel against NumPy")
    print(f"loops kernel vs NumPy on 6^4: max |diff| = {dl:.1e}")

    # 5. Weak coupling, beta = 48 on 8^4.
    lat = Lattice(8, 48.0, 8, 99)
    lat.sweep(30)
    vals = []
    for _ in range(15):
        lat.sweep(1)
        vals.append(lat.plaquettes()[:, :2].mean(axis=1).get())
    e, ee = stat(1 - np.mean(vals, axis=0))
    b = 48.
    series = 2 * (1 - 1 / 8**4) / b + 1.2208 / b**2
    print(f"beta=48: 1-<P> = {e:.6f}({ee*1e6:.0f}), series {series:.6f}, "
          f"next term 2.96/beta^3 = {2.96/b**3:.1e}")
    require(abs(e - series) < 5 * ee + 3 * 2.96 / b**3, "weak-coupling plaquette")
    hb = lat.heatbath_stats()
    require(hb["failures"] == 0, "heatbath hit MAXTRY")
    print(f"check: {time.perf_counter()-t_start:.0f} s, all assertions pass")


# ---------------------------------------------------------------------------- production

def throughput(lat):
    o, i = lat.timer["outer"], lat.timer["inner"]
    passes = 1 + lat.nor
    return {"outer_sweeps": lat.sweeps, "inner_sweeps": lat.inner_sweeps,
            "outer_seconds": o, "inner_seconds": i, "measure_seconds": lat.timer["measure"],
            "outer_link_updates_per_s": lat.sweeps * passes * 4 * lat.V * lat.R / o if o else None,
            "inner_link_updates_per_s": lat.inner_sweeps * passes * 2 * lat.V * lat.R / i if i else None,
            "peak_pool_bytes": int(cp.get_default_memory_pool().total_bytes())}


def production(args):
    t0 = time.perf_counter()
    device = init()
    N, R = args.side, args.replicas
    lat = Lattice(N, args.beta, R, args.seed, args.nor)
    lat.sweep(args.therm)
    acc = accumulators(R, N)
    for m in range(args.measurements):
        if m:
            lat.sweep(args.gap)
        lat.start_inner()
        lat.inner(args.inner)
        lat.measure(acc)
    a = host(acc)
    wall = time.perf_counter() - t0
    tp = throughput(lat)
    M = a["count"]
    result = {
        "program": "controls/line_lifetime.py", "device": device,
        "params": {"side": N, "beta": args.beta, "replicas": R, "therm": args.therm,
                   "measurements": args.measurements, "gap": args.gap, "inner": args.inner,
                   "nor": args.nor, "seed": args.seed},
        "wall_seconds": wall, "throughput": tp, "heatbath": lat.heatbath_stats(),
        "count": M,
        "sums": {"adj": a["adj"].tolist(), "pair": a["pair"].tolist(),
                 "moments": a["moments"].tolist(), "diag": a["diag"].tolist(),
                 "loopf": a["loopf"].tolist(), "loopa": a["loopa"].tolist()},
        "layout": {"adj": "R x N, index L-1", "pair": "R x N x (N/2+1), [r][L-1][distance]",
                   "moments": "R x 5: mean YA, YB, YA^2, YB^2, YA*YB over 3N^4 electric plaquettes",
                   "diag": "R x 6: spatial plaquette, temporal plaquette, |tr P_mu|/3 for mu=0..3",
                   "loopf": "R x N/2, index r-1: mean Re tr h_r/3 over 3N^4 (site, spatial i), "
                            "h_r = g(x,t) S_r g(x+r e_i,t)^dag S_r^dag, g = V_A^dag V_B, "
                            "S_r = U_i(x,t+1)...U_i(x+(r-1)e_i,t+1); h_r = Loop_A^dag Loop_B "
                            "for the r x 1 loop with two temporal sides",
                   "loopa": "R x N/2, index r-1: mean (|tr h_r|^2 - 1)/8, same h_r as loopf",
                   "sums": "each entry is a sum over measurements of the per-measurement average"},
    }
    if args.out:
        with open(args.out, "w") as fh:
            json.dump(result, fh)
    av = {k: a[k] / M for k in ("adj", "pair", "moments", "diag", "loopf", "loopa")}
    print(f"{device}: N={N} beta={args.beta} R={R} M={M} K={args.inner}  wall {wall:.1f} s")
    names = ["P_spatial", "P_temporal", "|P_0|", "|P_1|", "|P_2|", "|P_3|"]
    mean, err = stat(av["diag"])
    print("  ".join(f"{n}={m:.6f}({e*1e6:.0f})" for n, m, e in zip(names, mean, err)))
    mean, err = stat(av["moments"])
    rt, ert = stat(ratio(av["moments"]))
    print(f"<YA>={mean[0]:.5f}({err[0]*1e5:.0f}) <YB>={mean[1]:.5f}({err[1]*1e5:.0f}) "
          f"cov/var={rt:.5f}({ert*1e5:.0f})")
    mean, err = stat(av["adj"])
    pm, pe = stat(av["pair"])
    print("  L      adj[L]           pair[L][0..N/2]")
    for L in range(N):
        print(f"{L+1:3} {mean[L]:.6f}({err[L]*1e6:.0f}) " +
              " ".join(f"{v:.5f}" for v in pm[L]))
    for key in ("loopf", "loopa"):
        mean, err = stat(av[key])
        print(f"{key}[r=1..{N//2}] " + " ".join(f"{m:.6f}({e*1e6:.0f})" for m, e in zip(mean, err)))
    print(f"outer {tp['outer_link_updates_per_s']:.3g} link updates/s, inner "
          f"{tp['inner_link_updates_per_s'] or 0:.3g}/s, heatbath tries/sample "
          f"{result['heatbath']['tries_per_sample']:.3f}, pool {tp['peak_pool_bytes']/2**30:.2f} GiB")


def plateau(args):
    device = init()
    N, R = args.side, args.replicas
    ks = [0] + [2**j for j in range(64) if 2**j <= args.kmax]
    if ks[-1] != args.kmax:
        ks.append(args.kmax)
    lat = Lattice(N, args.beta, R, args.seed, args.nor)
    lat.sweep(args.therm)
    rows = []  # (config, k, R, 4)
    for c in range(args.measurements):
        if c:
            lat.sweep(args.gap)
        lat.start_inner()
        done, per_k = 0, []
        for k in ks:
            lat.inner(k - done)
            done = k
            acc = accumulators(R, N)
            lat.measure(acc, pairs=False)
            a = host(acc)
            per_k.append(np.stack([a["adj"][:, 0], a["adj"][:, N // 2 - 1], a["adj"][:, N - 1],
                                   ratio(a["moments"]), a["loopf"][:, 0],
                                   a["loopf"][:, N // 2 - 1]], axis=1))
        rows.append(per_k)
    rows = np.array(rows)                                   # (M, nk, R, 6)
    flat = rows.transpose(1, 0, 2, 3).reshape(len(ks), -1, 6)
    print(f"{device}: plateau N={N} beta={args.beta} R={R} configs={args.measurements}")
    print(f"{'k':>5} {'adj[1]':>16} {'adj[N/2]':>16} {'adj[N]':>16} {'cov/var':>16} "
          f"{'loopf[1]':>16} {'loopf[N/2]':>16}")
    for j, k in enumerate(ks):
        m, e = stat(flat[j])
        print(f"{k:5d} " + " ".join(f"{a:10.6f}({b*1e6:4.0f})" for a, b in zip(m, e)))
    if args.out:
        with open(args.out, "w") as fh:
            json.dump({"program": "controls/line_lifetime.py --plateau", "device": device,
                       "params": vars(args), "k": ks, "throughput": throughput(lat),
                       "columns": ["adj[1]", "adj[N/2]", "adj[N]", "cov/var", "loopf[1]",
                                   "loopf[N/2]"],
                       "values": rows.tolist(), "layout": "config x k x replica x column"}, fh)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="quick self-test")
    ap.add_argument("--plateau", action="store_true", help="overlap against inner sweeps")
    ap.add_argument("--side", type=int, default=8)
    ap.add_argument("--beta", type=float, default=6.0)
    ap.add_argument("--replicas", type=int, default=8)
    ap.add_argument("--therm", type=int, default=200)
    ap.add_argument("--measurements", type=int, default=10)
    ap.add_argument("--gap", type=int, default=10, help="outer sweeps between measurements")
    ap.add_argument("--inner", type=int, default=64, help="inner sweeps K per measurement")
    ap.add_argument("--kmax", type=int, default=256)
    ap.add_argument("--nor", type=int, default=3, help="overrelaxation passes per sweep")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--out", help="JSON output path")
    args = ap.parse_args()
    if args.check:
        check()
    elif args.plateau:
        plateau(args)
    else:
        production(args)


if __name__ == "__main__":
    main()
