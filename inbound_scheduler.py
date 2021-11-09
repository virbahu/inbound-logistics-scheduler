import numpy as np
def schedule_inbound(shipments, n_docks=6, start_hour=6, end_hour=22):
    slots_per_dock=end_hour-start_hour
    dock_schedule=np.zeros((n_docks,slots_per_dock))
    assignments=[]
    ranked=sorted(shipments,key=lambda s:(-s.get("priority",0),s["preferred_hour"]))
    for ship in ranked:
        duration=ship["unload_hours"]
        preferred=ship["preferred_hour"]-start_hour
        best_dock=None; best_start=None; best_gap=float('inf')
        for d in range(n_docks):
            for h in range(max(0,preferred-2),min(slots_per_dock-duration+1,preferred+3)):
                if all(dock_schedule[d,h:h+duration]==0):
                    gap=abs(h-preferred)
                    if gap<best_gap: best_gap=gap; best_dock=d; best_start=h
        if best_dock is not None:
            dock_schedule[best_dock,best_start:best_start+duration]=1
            assignments.append({"shipment":ship["id"],"dock":best_dock+1,"start":best_start+start_hour,
                              "end":best_start+start_hour+duration})
        else:
            assignments.append({"shipment":ship["id"],"dock":None,"start":None,"status":"unscheduled"})
    utilization=np.mean(dock_schedule)*100
    return {"assignments":assignments,"dock_utilization":round(utilization,1)}
if __name__=="__main__":
    ships=[{"id":f"SH-{i}","preferred_hour":np.random.randint(8,18),"unload_hours":np.random.randint(1,4),"priority":np.random.randint(0,3)} for i in range(15)]
    r=schedule_inbound(ships)
    print(f"Utilization: {r['dock_utilization']}%")
    for a in r["assignments"][:5]: print(a)
