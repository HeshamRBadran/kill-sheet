import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from openpyxl import Workbook
from pygments.styles.dracula import background

# ================= ROOT =================
root = tk.Tk()
root.title("Well Kill Sheet Calculator")
root.geometry("1800x800")

# ================= VALIDATION =================
def is_decimal(v):
    if v == "":
        return True
    try:
        float(v)
        return True
    except:
        return False

vcmd = root.register(is_decimal)

def val(v):
    try:
        return float(v.get())
    except:
        return 0.0

# ================= MAIN =================
main = ttk.Frame(root, padding=10)
main.pack(fill="both", expand=True)
for i in range(4):
    main.columnconfigure(i, weight=1)

# ================= INPUT DATA =================
input_f = ttk.Labelframe(main, text="Input Data", padding=10)
input_f.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)

def input_row(r, text, var, unit):
    ttk.Label(input_f, text=text).grid(row=r, column=0, sticky="w", pady=4)
    ttk.Entry(input_f, textvariable=var, width=10,
              validate="key", validatecommand=(vcmd,"%P")).grid(row=r, column=1, pady=4)
    ttk.Label(input_f, text=unit).grid(row=r, column=2, sticky="w", pady=4)

omw = tk.StringVar()
tvd = tk.StringVar()
csd = tk.StringVar()
pump_out = tk.StringVar()
sidpp = tk.StringVar()
sicp = tk.StringVar()
kr_psi = tk.StringVar()
kr_spm = tk.StringVar()

input_row(0,"Original Mud Weight",omw,"ppg")
input_row(1,"True Vertical Depth",tvd,"ft")
input_row(2,"Casing Setting Depth",csd,"ft")
input_row(3,"Pump Output",pump_out,"bbl/stk")
input_row(4,"SIDPP",sidpp,"psi")
input_row(5,"SICP",sicp,"psi")
input_row(6,"Kill Rate Pressure",kr_psi,"psi")
input_row(7,"Kill Rate Speed",kr_spm,"stk/min")

# ================= DRILL STRING VOLUME =================
ds_f = ttk.Labelframe(main, text="Drill String Volume (Inside)", padding=10)
ds_f.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)

headers = ["Component","Capacity (bbl/ft)","Length (ft)","Volume (bbl)"]
for c,h in enumerate(headers):
    ttk.Label(ds_f, text=h, font=("Arial",9,"bold")).grid(row=0, column=c, pady=6)

dp_cap, dp_len, dp_vol = tk.StringVar(), tk.StringVar(), tk.StringVar()
hwdp_cap, hwdp_len, hwdp_vol = tk.StringVar(), tk.StringVar(), tk.StringVar()
dc_cap, dc_len, dc_vol = tk.StringVar(), tk.StringVar(), tk.StringVar()
ds_total = tk.StringVar()

def ds_row(r,name,cap,lng,vol):
    ttk.Label(ds_f,text=name).grid(row=r,column=0,sticky="w",pady=6)
    ttk.Entry(ds_f,textvariable=cap,width=10,
              validate="key",validatecommand=(vcmd,"%P")).grid(row=r,column=1,pady=6)
    ttk.Entry(ds_f,textvariable=lng,width=10,
              validate="key",validatecommand=(vcmd,"%P")).grid(row=r,column=2,pady=6)
    ttk.Entry(ds_f,textvariable=vol,width=12,state="readonly").grid(row=r,column=3,pady=6)

ds_row(1,"Drill Pipe",dp_cap,dp_len,dp_vol)
ds_row(2,"HWDP",hwdp_cap,hwdp_len,hwdp_vol)
ds_row(3,"Drill Collars",dc_cap,dc_len,dc_vol)

ttk.Separator(ds_f).grid(row=4,column=0,columnspan=4,sticky="ew",pady=6)

ttk.Label(ds_f,text="TOTAL DRILL STRING",font=("Arial",9,"bold")).grid(row=5,column=0,sticky="w")
ttk.Entry(ds_f,textvariable=ds_total,state="readonly",width=12).grid(row=5,column=3)

# ================= ANNULAR VOLUME =================
ann_f = ttk.Labelframe(main, text="Annular Volume (Outside)", padding=10)
ann_f.grid(row=0, column=2, sticky="nsew", padx=5, pady=5)

for c,h in enumerate(headers):
    ttk.Label(ann_f,text=h,font=("Arial",9,"bold")).grid(row=0,column=c,pady=6)

dc_oh_cap, dc_oh_len, dc_oh_vol = tk.StringVar(), tk.StringVar(), tk.StringVar()
dp_oh_cap, dp_oh_len, dp_oh_vol = tk.StringVar(), tk.StringVar(), tk.StringVar()
dp_csg_cap, dp_csg_len, dp_csg_vol = tk.StringVar(), tk.StringVar(), tk.StringVar()
oh_total = tk.StringVar()
ann_total = tk.StringVar()

def ann_row(r,name,cap,lng,vol):
    ttk.Label(ann_f,text=name).grid(row=r,column=0,sticky="w",pady=6)
    ttk.Entry(ann_f,textvariable=cap,width=10,
              validate="key",validatecommand=(vcmd,"%P")).grid(row=r,column=1,pady=6)
    ttk.Entry(ann_f,textvariable=lng,width=10,
              validate="key",validatecommand=(vcmd,"%P")).grid(row=r,column=2,pady=6)
    ttk.Entry(ann_f,textvariable=vol,width=12,state="readonly").grid(row=r,column=3,pady=6)

ann_row(1,"DC / Open Hole",dc_oh_cap,dc_oh_len,dc_oh_vol)
ann_row(2,"DP / Open Hole",dp_oh_cap,dp_oh_len,dp_oh_vol)
ann_row(3,"DP / Casing",dp_csg_cap,dp_csg_len,dp_csg_vol)

ttk.Separator(ann_f).grid(row=4,column=0,columnspan=4,sticky="ew",pady=6)

ttk.Label(ann_f,text="Open Hole Total",font=("Arial",9,"bold")).grid(row=5,column=0,sticky="w")
ttk.Entry(ann_f,textvariable=oh_total,state="readonly",width=12).grid(row=5,column=3)

ttk.Label(ann_f,text="TOTAL ANNULAR",font=("Arial",9,"bold")).grid(row=6,column=0,sticky="w")
ttk.Entry(ann_f,textvariable=ann_total,state="readonly",width=12).grid(row=6,column=3)

# ================= CALCULATIONS =================
calc_f = ttk.Labelframe(main, text="Calculations", padding=10)
calc_f.grid(row=0, column=3, sticky="nsew", padx=5, pady=5)

sb_stk = tk.StringVar()
bs_stk = tk.StringVar()
kmw = tk.StringVar()
icp = tk.StringVar()
fcp = tk.StringVar()

def calc_row(r,label,var,unit):
    ttk.Label(calc_f,text=label).grid(row=r,column=0,sticky="w",pady=4)
    ttk.Entry(calc_f,textvariable=var,state="readonly",width=10).grid(row=r,column=1)
    ttk.Label(calc_f,text=unit).grid(row=r,column=2,sticky="w")

calc_row(0,"Surface → Bit Strokes",sb_stk,"stk")
calc_row(1,"Bit → Surface Strokes",bs_stk,"stk")
calc_row(2,"Kill Mud Weight",kmw,"ppg")
calc_row(3,"ICP",icp,"psi")
calc_row(4,"FCP",fcp,"psi")

# ================= KILL TABLE & PLOT =================
bottom = ttk.Frame(main)
bottom.grid(row=1,column=0,columnspan=4,sticky="nsew")

kill_f = ttk.Labelframe(bottom,text="Kill Sheet Table",padding=8)
kill_f.pack(side="left",fill="both",expand=True,padx=5)

plot_f = ttk.Labelframe(bottom,text="Kill Sheet Plot",padding=8)
plot_f.pack(side="right",fill="both",expand=True,padx=5)

tree = ttk.Treeview(kill_f,columns=("stk","spm","dp"),show="headings",height=18)
tree.heading("stk",text="Strokes")
tree.heading("spm",text="SPM")
tree.heading("dp",text="DP Pressure (psi)")
tree.column("stk",width=90,anchor="center")
tree.column("spm",width=80,anchor="center")
tree.column("dp",width=150,anchor="e")
tree.pack(fill="both",expand=True)

fig, ax = plt.subplots(figsize=(7,4))
canvas = FigureCanvasTkAgg(fig, plot_f)
canvas.get_tk_widget().pack(fill="both",expand=True)

# ================= UPDATE =================
def update(*args):
    # Drill string
    dpv = val(dp_cap)*val(dp_len)
    hwv = val(hwdp_cap)*val(hwdp_len)
    dcv = val(dc_cap)*val(dc_len)
    dp_vol.set(f"{dpv:.3f}")
    hwdp_vol.set(f"{hwv:.3f}")
    dc_vol.set(f"{dcv:.3f}")
    ds = dpv+hwv+dcv
    ds_total.set(f"{ds:.3f}")

    # Annular
    dc_oh = val(dc_oh_cap)*val(dc_oh_len)
    dp_oh = val(dp_oh_cap)*val(dp_oh_len)
    dp_cs = val(dp_csg_cap)*val(dp_csg_len)
    dc_oh_vol.set(f"{dc_oh:.3f}")
    dp_oh_vol.set(f"{dp_oh:.3f}")
    dp_csg_vol.set(f"{dp_cs:.3f}")
    oh = dc_oh+dp_oh
    oh_total.set(f"{oh:.3f}")
    ann = oh+dp_cs
    ann_total.set(f"{ann:.3f}")

    if val(pump_out)<=0:
        return

    sb = ds/val(pump_out)
    bs = ann/val(pump_out)
    sb_stk.set(f"{sb:.0f}")
    bs_stk.set(f"{bs:.0f}")

    if val(tvd)>0 and val(omw)>0:
        kmw_val = val(sidpp)/(0.052*val(tvd))+val(omw)
        kmw.set(f"{kmw_val:.2f}")
        ic = val(sidpp)+val(kr_psi)
        fc = kmw_val/val(omw)*val(kr_psi)
        icp.set(f"{ic:.0f}")
        fcp.set(f"{fc:.0f}")

        tree.delete(*tree.get_children())
        ax.clear()

        step = max(int(val(kr_spm)),5)
        xs,ys=[],[]
        for s in range(0,int(sb)+1,step):
            dp = ic-(ic-fc)*(s/sb)
            tree.insert("", "end", values=(s,int(val(kr_spm)),round(dp,1)))
            xs.append(s)
            ys.append(dp)

        ax.plot(xs,ys,marker="o")
        ax.set_xlabel("Strokes")
        ax.set_ylabel("DP Pressure (psi)")
        ax.grid(True)
        canvas.draw()

for v in [
    dp_cap,dp_len,hwdp_cap,hwdp_len,dc_cap,dc_len,
    dc_oh_cap,dc_oh_len,dp_oh_cap,dp_oh_len,
    dp_csg_cap,dp_csg_len,pump_out,omw,tvd,
    sidpp,kr_psi,kr_spm
]:
    v.trace_add("write",update)

def export_excel():
    wb = Workbook()
    ws = wb.active
    ws.title = "Kill Sheet"

    ws.append(["Original MW", omw.get()])
    ws.append(["TVD", tvd.get()])
    ws.append(["Casing Depth", csd.get()])
    ws.append(["SIDPP", sidpp.get()])
    ws.append(["SICP", sicp.get()])
    ws.append([])

    ws.append(["Drill String Volumes"])
    ws.append(["Component","Capacity","Length","Volume"])
    ws.append(["DP", dp_cap.get(), dp_len.get(), dp_vol.get()])
    ws.append(["HWDP", hwdp_cap.get(), hwdp_len.get(), hwdp_vol.get()])
    ws.append(["DC", dc_cap.get(), dc_len.get(), dc_vol.get()])
    ws.append(["Total","","", ds_total.get()])
    ws.append([])

    ws.append(["Annular Volumes"])
    ws.append(["Section","Capacity","Length","Volume"])
    ws.append(["DC/OH", dc_oh_cap.get(), dc_oh_len.get(), dc_oh_vol.get()])
    ws.append(["DP/OH", dp_oh_cap.get(), dp_oh_len.get(), dp_oh_vol.get()])
    ws.append(["DP/Csg", dp_csg_cap.get(), dp_csg_len.get(), dp_csg_vol.get()])
    ws.append(["Total Annular","","", ann_total.get()])
    ws.append([])

    ws.append(["Kill Sheet"])
    ws.append(["Strokes","DP Pressure"])
    for row in tree.get_children():
        ws.append(tree.item(row)["values"])

    wb.save("Kill_Sheet.xlsx")
ttk.Button(input_f, text="Export Excel", command=export_excel).grid(column=1, row=9, padx=20, pady=20)
root.mainloop()
