import sim
FDTD, CSX, port, nf2ff, mesh = sim.build(sim.P)
for p in CSX.GetAllProperties():
    prims = p.GetAllPrimitives()
    print(f"{p.GetName():28s} {type(p).__name__:18s} primitives={len(prims)}  "
          f"priorities={[q.GetPriority() for q in prims]}")
print("grid lines x,y,z:", [len(mesh.GetLines(d)) for d in "xyz"])
