import builtins, os, sys, glob, time

KIT = r'C:/Users/usr/AppData/Local/Temp/makefun-bounty/kit2/mst/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-kit/examples'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'test_output')
os.makedirs(OUT, exist_ok=True)

real_open = builtins.open
def fake_open(path, *a, **k):
    p = str(path).replace('\\', '/')
    if p.startswith('/input/'):
        return real_open(os.path.join(KIT, 'input', p[len('/input/'):]), *a, **k)
    if p.startswith('/output/'):
        return real_open(os.path.join(OUT, p[len('/output/'):]), 'w')
    return real_open(path, *a, **k)
builtins.open = fake_open

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main

ok = True
for inp in sorted(glob.glob(os.path.join(KIT, 'input', '*.in'))):
    name = os.path.splitext(os.path.basename(inp))[0]
    ref = real_open(os.path.join(KIT, 'reference', name + '.out')).read().strip()
    t0 = time.perf_counter()
    main.main(name) if hasattr(main, 'main') else None
    dt = time.perf_counter() - t0
    got = real_open(os.path.join(OUT, name + '.out')).read().strip()
    status = 'OK' if got == ref else 'FAIL'
    if got != ref:
        ok = False
    print(f'{name}: got={got} expected={ref} {status} ({dt*1000:.1f} ms)')

# big graph
big = 'C:/Users/usr/AppData/Local/Temp/makefun-bounty/kit2/mst/big.in'
if os.path.exists(big):
    real_open_big = real_open(big).read()
    first = real_open_big.split(b'\n', 1)[0].decode()
    n, m = map(int, first.split())
    def big_input_reader(path, *a, **k):
        import io
        if str(path).startswith('/input/'):
            return io.BytesIO(real_open_big)
        return fake_open(path, *a, **k)
    builtins.open = big_input_reader
    t0 = time.perf_counter()
    main.main('big') if hasattr(main, 'main') else None
    dt = time.perf_counter() - t0
    got = real_open(os.path.join(OUT, 'big.out')).read().strip()
    print(f'big: n={n} m={m} answer={got} time={dt:.3f} s (cap 1.05 s)')

print('ALL OK' if ok else 'SOME FAILURES')
