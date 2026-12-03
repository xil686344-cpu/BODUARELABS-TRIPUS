#!/usr/bin/env python3
# Tripus — © 2026 BoduareLabs — Licenza MIT (vedi LICENSE)
"""Agente di viaggi in tasca: dimmi dove vuoi andare, i tuoi interessi,
quante persone siete e il budget — organizza tutto lui.

Solo stdlib Python 3.8 + tkinter: gira su Catalina (10.15).
Pianificatore offline integrato (niente rete, niente chiavi) + AI
opzionale (Ollama locale o cloud) per itinerari piu ricchi.

Uso:
  cp config-esempio.json config.json   # offline (default, niente chiave)
  # ...oppure: cp config-esempio-ollama.json config.json  # AI locale
  python3 tripus.py
""";
import os
import queue
import threading
import tkinter as tk
import webbrowser
from tkinter import filedialog, messagebox

from core import config, history, links, planner

TITOLO = "Tripus \u2014 il tuo agente di viaggi in tasca"
INTERESSI = ["mare", "montagna", "cultura", "cibo", "nightlife",
             "natura", "shopping", "sport", "relax", "famiglia"]
STILI = ["rilassato", "bilanciato", "intenso"]


class App:
    def __init__(self, root, cfg):
        self.root = root
        self.cfg = cfg
        self.piano = None
        self.coda = queue.Queue()
        root.title(TITOLO)
        root.geometry("880x700")

        alto = tk.Frame(root)
        alto.pack(fill="x", padx=10, pady=8)
        tk.Label(alto, text="Destinazione:").grid(row=0, column=0,
                                                  sticky="e")
        self.dest_var = tk.StringVar()
        tk.Entry(alto, textvariable=self.dest_var,
                 width=28).grid(row=0, column=1, sticky="w", padx=4)
        tk.Label(alto, text="Giorni:").grid(row=0, column=2, sticky="e")
        self.giorni_var = tk.StringVar(value="7")
        tk.Spinbox(alto, from_=1, to=60, width=4,
                   textvariable=self.giorni_var).grid(row=0, column=3,
                                                      padx=4)
        tk.Label(alto, text="Persone:").grid(row=0, column=4, sticky="e")
        self.persone_var = tk.StringVar(value="2")
        tk.Spinbox(alto, from_=1, to=20, width=4,
                   textvariable=self.persone_var).grid(row=0, column=5,
                                                       padx=4)
        tk.Label(alto, text="Budget \u20ac:").grid(row=1, column=0,
                                                    sticky="e", pady=4)
        self.budget_var = tk.StringVar(value="2000")
        tk.Entry(alto, textvariable=self.budget_var,
                 width=12).grid(row=1, column=1, sticky="w", padx=4)
        tk.Label(alto, text="Stile:").grid(row=1, column=2, sticky="e")
        self.stile_var = tk.StringVar(value=cfg.get("stile", "bilanciato"))
        tk.OptionMenu(alto, self.stile_var,
                      *STILI).grid(row=1, column=3, sticky="w")
        self.btn_go = tk.Button(alto, text="Organizza il viaggio",
                                command=self.via, width=20)
        self.btn_go.grid(row=1, column=4, columnspan=2, padx=4)

        inter = tk.LabelFrame(root, text="I tuoi interessi")
        inter.pack(fill="x", padx=10, pady=(0, 6))
        self.int_vars = {}
        for i, k in enumerate(INTERESSI):
            v = tk.BooleanVar(value=k in ("cibo", "cultura", "relax"))
            self.int_vars[k] = v
            tk.Checkbutton(inter, text=k.capitalize(),
                           variable=v).grid(row=i // 5, column=i % 5,
                                            sticky="w", padx=8)

        corpo = tk.Frame(root)
        corpo.pack(fill="both", expand=True, padx=10)
        sx = tk.Frame(corpo)
        sx.pack(side="left", fill="both", expand=True, padx=(0, 5))
        tk.Label(sx, text="Il tuo piano di viaggio:",
                 font=("TkDefaultFont", 11, "bold")).pack(anchor="w")
        self.piano_txt = tk.Text(sx, wrap="word", state="disabled")
        self.piano_txt.pack(fill="both", expand=True)
        dx = tk.Frame(corpo, width=250)
        dx.pack(side="left", fill="y", padx=(5, 0))
        dx.pack_propagate(False)
        tk.Label(dx, text="Budget:",
                 font=("TkDefaultFont", 11, "bold")).pack(anchor="w")
        self.budget_txt = tk.Text(dx, height=12, width=32, wrap="word",
                                  state="disabled")
        self.budget_txt.pack(fill="x")
        tk.Label(dx, text="Prenota:",
                 font=("TkDefaultFont", 11,
                       "bold")).pack(anchor="w", pady=(8, 0))
        self.link_frame = tk.Frame(dx)
        self.link_frame.pack(fill="x")
        for s in cfg.get("sites", []):
            if s in links.SITES:
                b = tk.Button(self.link_frame, text=links.SITES[s][0],
                              command=lambda s=s: self.apri(s),
                              state="disabled", width=20)
                b.pack(pady=2)
                setattr(self, "link_" + s, b)
        tk.Button(dx, text="Esporta piano…",
                  command=self.esporta).pack(pady=(10, 2))

        tk.Label(root, text="Viaggi salvati:",
                 font=("TkDefaultFont", 11, "bold")).pack(anchor="w",
                                                          padx=10)
        self.storico = tk.Listbox(root, height=4)
        self.storico.pack(fill="x", padx=10, pady=(0, 4))
        self.storico.bind("<Double-Button-1>", self.carica)
        self.ricarica_storico()

        self.stato_var = tk.StringVar(
            value="provider: %s \u00b7 modello: %s"
            % (cfg.get("provider"), cfg.get("model", "\u2014")))
        tk.Label(root, textvariable=self.stato_var, relief="sunken",
                 anchor="w").pack(fill="x", side="bottom")
        root.after(200, self.poll)

    # -- pianificazione (thread) --------------------------------------
    def inputs(self):
        try:
            giorni = max(1, min(60, int(self.giorni_var.get())))
        except ValueError:
            giorni = 7
        try:
            persone = max(1, min(20, int(self.persone_var.get())))
        except ValueError:
            persone = 2
        try:
            budget = max(100, float(self.budget_var.get().replace(
                ".", "").replace(",", ".")))
        except ValueError:
            budget = 2000.0
        return {"destinazione": self.dest_var.get().strip() or "Ovunque",
                "giorni": giorni,
                "persone": persone,
                "budget": budget,
                "stile": self.stile_var.get(),
                "interessi": [k for k, v in self.int_vars.items()
                              if v.get()]}

    def via(self):
        self.btn_go.config(state="disabled")
        self.stato_var.set("organizzo il tuo viaggio\u2026")
        t = threading.Thread(target=self.lavora, args=(self.inputs(),),
                             daemon=True)
        t.start()

    def lavora(self, inp):
        try:
            piano, _raw = planner.plan(self.cfg, inp)
            self.coda.put(("ok", piano))
        except Exception as e:  # noqa: BLE001 - mostrato in UI
            self.coda.put(("err", str(e)))

    def poll(self):
        try:
            while True:
                kind, payload = self.coda.get_nowait()
                if kind == "ok":
                    self.mostra(payload)
                else:
                    messagebox.showerror("Errore", payload)
                    self.stato_var.set("errore: %s" % payload)
                    self.btn_go.config(state="normal")
        except queue.Empty:
            pass
        self.root.after(200, self.poll)

    def mostra(self, piano):
        self.piano = piano
        self.piano_txt.config(state="normal")
        self.piano_txt.delete("1.0", "end")
        self.piano_txt.insert("end", planner.format_testo(piano))
        self.piano_txt.config(state="disabled")
        self.budget_txt.config(state="normal")
        self.budget_txt.delete("1.0", "end")
        self.budget_txt.insert("end", planner.format_budget(piano))
        self.budget_txt.config(state="disabled")
        for s in self.cfg.get("sites", []):
            if s in links.SITES:
                getattr(self, "link_" + s).config(state="normal")
        self.btn_go.config(state="normal")
        self.stato_var.set("pronto: %s, %d giorni, %d persone" % (
            piano.get("destinazione", "?"), piano.get("giorni", 0),
            piano.get("persone", 0)))
        history.add(self.cfg["workspace"],
                    {"destinazione": piano.get("destinazione", "?"),
                     "giorni": piano.get("giorni", 0),
                     "persone": piano.get("persone", 0),
                     "budget": piano.get("budget", 0),
                     "file": history.save_plan(self.cfg["workspace"],
                                               piano)})
        self.ricarica_storico()

    # -- link / export / storico --------------------------------------
    def apri(self, site):
        if not self.piano:
            return
        webbrowser.open(links.url(site, self.piano.get("destinazione",
                                                       "")))
        self.stato_var.set("aperto %s" % links.SITES[site][0])

    def esporta(self):
        if not self.piano:
            messagebox.showinfo("Tripus", "prima organizza un viaggio")
            return
        p = filedialog.asksaveasfilename(
            title="Esporta piano di viaggio",
            defaultextension=".md",
            filetypes=[("Markdown", "*.md"), ("Testo", "*.txt")])
        if not p:
            return
        txt = (planner.format_markdown(self.piano) if p.endswith(".md")
               else planner.format_testo(self.piano))
        with open(p, "w", encoding="utf-8") as f:
            f.write(txt)
        self.stato_var.set("esportato: %s" % p)

    def ricarica_storico(self):
        self.storico.delete(0, "end")
        for h in history.load(self.cfg["workspace"]):
            self.storico.insert("end", "%s \u2014 %s, %dg, %dp, \u20ac%s" % (
                h.get("quando", "?")[:10], h.get("destinazione", "?"),
                h.get("giorni", 0), h.get("persone", 0),
                planner.euro(h.get("budget", 0))))

    def carica(self, _ev=None):
        sel = self.storico.curselection()
        if not sel:
            return
        h = history.load(self.cfg["workspace"])[sel[0]]
        piano = history.load_plan(self.cfg["workspace"], h.get("file",
                                                               ""))
        if piano:
            self.mostra_salvato(piano)
        else:
            messagebox.showinfo("Tripus", "file del piano non trovato")

    def mostra_salvato(self, piano):
        self.piano = piano
        self.piano_txt.config(state="normal")
        self.piano_txt.delete("1.0", "end")
        self.piano_txt.insert("end", planner.format_testo(piano))
        self.piano_txt.config(state="disabled")
        self.budget_txt.config(state="normal")
        self.budget_txt.delete("1.0", "end")
        self.budget_txt.insert("end", planner.format_budget(piano))
        self.budget_txt.config(state="disabled")
        for s in self.cfg.get("sites", []):
            if s in links.SITES:
                getattr(self, "link_" + s).config(state="normal")


def main():
    qui = os.path.dirname(os.path.abspath(__file__))
    os.chdir(qui)
    cfg = config.load("config.json" if os.path.exists("config.json")
                      else "config-esempio.json")
    cfg["_llm_key"] = config.llm_key(cfg)
    root = tk.Tk()
    App(root, cfg)
    root.mainloop()


if __name__ == "__main__":
    main()
