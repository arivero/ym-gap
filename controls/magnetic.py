"""Fixed-boundary Wilson Hessian on a constant Abelian SU(3) background.

The GPU evaluates transported Lie vectors on each plaquette. The CPU check
uses finite differences of full SU(3) products and no transport formula.
"""
import argparse
from math import pi
import numpy as np

from cells import geometry, group_exp


def limit(field):
    q = 1/12-1/(2*pi**2)
    return 3*pi**2-1.5*field+field**2*q/4


def cpu(length, field):
    _, edges, _, faces = geometry(length)
    pauli = -.5j*np.array([[[0, 1], [1, 0]],
                           [[0, -1j], [1j, 0]],
                           [[1, 0], [0, -1]]], dtype=complex)
    generators = np.zeros((3, 3, 3), dtype=complex)
    generators[:, :2, :2] = pauli
    axes = np.array([axis for x, axis in edges])
    start = np.array([x for x, axis in edges])/length
    mid = start + np.eye(4)[axes]/(2*length)
    angle = field/(2*length)*np.where(
        axes == 1, .5-start[:, 2], np.where(axes == 2, start[:, 1]-.5, 0.))
    base = group_exp(angle[:, None, None]*generators[2])
    f = np.sin(pi*mid).prod(axis=1)
    w = f[:, None, None]*np.stack((np.zeros((3, 3)), generators[0],
                                   -generators[1], np.zeros((3, 3))))[axes]
    # Enforce the fixed boundary exactly, also at sin(pi).
    w[np.any((mid == 0) | (mid == 1), axis=1)] = 0
    size = np.sum(np.abs(w)**2)

    def cost(t):
        links = group_exp(t*w) @ base
        a, b, c, d = [links[faces[:, j]] for j in range(4)]
        return np.sum(np.abs(a @ b - d @ c)**2)/2

    center = cost(0)
    def second(step):
        return (cost(step)+cost(-step)-2*center)/step**2
    return length**2*(4*second(.002)-second(.004))/(3*size)


CUDA = r"""
struct Link {
    double angle, x, y;
};

__device__ Link link(const int* pos, int axis, int L, double field) {
    Link u = {0., 0., 0.};
    if (axis != 1 && axis != 2) return u;
    u.angle = (field/(2*L)) * (axis == 1 ? .5-pos[2]/double(L)
                                            : pos[1]/double(L)-.5);
    double f = 1.;
    #pragma unroll
    for (int d=0; d<4; ++d) {
        if (d != axis && (pos[d] == 0 || pos[d] == L)) return u;
        f *= sinpi((pos[d]+(d == axis ? .5 : 0.))/L);
    }
    if (axis == 1) u.x = f;
    else u.y = -f;
    return u;
}

extern "C" __global__ void magnetic(int L, double field, long long count,
                                      double* cost, double* norm) {
    long long k = blockIdx.x * (long long)blockDim.x + threadIdx.x;
    double sum = 0., weight = 0.;
    for (; k<count; k+=(long long)blockDim.x*gridDim.x) {
        long long id = k;
        int pos[4];
        #pragma unroll
        for (int d=0; d<4; ++d) { pos[d] = id%(L+1); id /= L+1; }
        Link origin[4];
        #pragma unroll
        for (int i=0; i<4; ++i) {
            origin[i] = link(pos, i, L, field);
            if (pos[i] < L)
                weight += .5*(origin[i].x*origin[i].x+origin[i].y*origin[i].y);
        }
        for (int i=0; i<4; ++i) {
            if (pos[i] == L) continue;
            for (int j=i+1; j<4; ++j) {
                if (pos[j] == L || (i == 0 && j == 3)) continue;
                Link u[4];
                u[0] = origin[i];
                ++pos[i]; u[1] = link(pos, j, L, field); --pos[i];
                ++pos[j]; u[2] = link(pos, i, L, field); --pos[j];
                u[3] = origin[j];
                double angle = 0., sx = 0., sy = 0., cross = 0.;
                #pragma unroll
                for (int n=0; n<4; ++n) {
                    if (n>=2) angle -= u[n].angle;
                    double s, c;
                    sincos(angle, &s, &c);
                    double sign = n<2 ? 1. : -1.;
                    double x = sign*(c*u[n].x-s*u[n].y);
                    double y = sign*(s*u[n].x+c*u[n].y);
                    cross += sx*y-sy*x;
                    sx += x; sy += y;
                    if (n<2) angle += u[n].angle;
                }
                sum += .5*cos(.5*angle)*(sx*sx+sy*sy)+sin(.5*angle)*cross;
            }
        }
    }
    int out = blockIdx.x*blockDim.x+threadIdx.x;
    cost[out] = sum;
    norm[out] = weight;
}
"""


def gpu_runner():
    import cupy as cp
    print("Device", cp.cuda.runtime.getDeviceProperties(0)["name"].decode(),
          "CuPy", cp.__version__)
    kernel = cp.RawKernel(CUDA, "magnetic")
    blocks, threads = 1024, 128
    cost = cp.empty(blocks*threads, dtype=cp.float64)
    norm = cp.empty_like(cost)

    def calculate(length, field):
        kernel((blocks,), (threads,), (np.int32(length), np.float64(field),
                                       np.int64((length+1)**4), cost, norm))
        size = float(cp.sum(norm))
        if not np.isclose(size, length**4/16, rtol=2e-12):
            raise ArithmeticError("wrong number of tangent directions")
        return float(cp.sum(cost))*length**2/size
    return calculate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gpu", action="store_true")
    parser.add_argument("--largest", type=int, choices=(32, 64, 96, 128), default=64)
    opts = parser.parse_args()
    calculate = gpu_runner() if opts.gpu else cpu
    print("L    B      scaled curvature      continuum     CPU disagreement")
    sizes = [4, 8] + ([16, 32, 64, 96, 128] if opts.gpu else [])
    for length in sizes:
        if length > opts.largest:
            continue
        for field in (0., 20., 24., 40.):
            value = calculate(length, field)
            error = "-"
            if opts.gpu and length <= 8:
                other = cpu(length, field)
                if not abs(value-other) < 1e-6:
                    raise ArithmeticError("CPU and CUDA Hessians disagree")
                error = f"{abs(value-other):.3g}"
            if not field and abs(value-12*length**2*np.sin(pi/(2*length))**2) > 1e-6:
                raise ArithmeticError("flat test mode")
            if length >= 8 and ((field >= 24) != (value < 0)):
                raise ArithmeticError("magnetic sign")
            if length >= 32 and abs(value-limit(field)) > 2000/length**2:
                raise ArithmeticError("second-order scaling")
            print(f"{length:3} {field:4.0f} {value:22.10f} {limit(field):15.8f}   {error}")


if __name__ == "__main__":
    main()
