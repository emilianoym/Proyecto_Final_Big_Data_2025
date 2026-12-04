"""Descarga reproducible de registros públicos de vivienda de 2025."""
import argparse
import csv
import json
import os
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

FUENTES = {
    "hpd": ("wvxf-dwi5", ("violationid","inspectiondate","boro","class","ordernumber"), "inspectiondate", ""),
    "q311": ("erm2-nwe9", ("unique_key","created_date","borough","agency","complaint_type"), "created_date", " AND agency='HPD'"),
}

def consultar(dataset, parametros):
    url = f"https://data.cityofnewyork.us/resource/{dataset}.json?{urlencode(parametros)}"
    hdr = {"User-Agent": "ProyectoViviendaNYC/1.0", "Accept": "application/json"}
    if os.getenv("SOCRATA_APP_TOKEN"):
        hdr["X-App-Token"] = os.environ["SOCRATA_APP_TOKEN"]
    for intento in range(5):
        try:
            with urlopen(Request(url, headers=hdr), timeout=120) as respuesta:
                return json.load(respuesta)
        except (URLError, TimeoutError) as error:
            if isinstance(error, HTTPError) and error.code not in (429, 500, 502, 503, 504):
                raise
            if intento == 4:
                raise
            time.sleep(2 ** intento)

def descargar_todo(destino):
    destino.mkdir(parents=True, exist_ok=True)
    for nombre, (dataset, campos, fecha, filtro) in FUENTES.items():
        parcial = destino / f"{nombre}.partial"
        total = 0
        with parcial.open("w", encoding="utf-8", newline="") as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=campos)
            escritor.writeheader()
            for mes in range(1, 13):
                inicio = f"2025-{mes:02}-01T00:00:00"
                fin = f"2025-{mes+1:02}-01T00:00:00" if mes < 12 else "2026-01-01T00:00:00"
                donde = f"{fecha} >= '{inicio}' AND {fecha} < '{fin}'{filtro}"
                esperado = int(consultar(dataset, {"$select":"count(*) AS n","$where":donde})[0]["n"])
                mensual = 0
                for offset in range(0, esperado, 25000):
                    filas = consultar(dataset, {
                        "$select": ",".join(campos), "$where": donde,
                        "$order": f"{fecha}, {campos[0]}, :id", "$limit": 25000, "$offset": offset,
                    })
                    escritor.writerows(filas)
                    mensual += len(filas)
                if mensual != esperado:
                    raise RuntimeError(f"{nombre} mes {mes}: se esperaban {esperado} filas, llegaron {mensual}.")
                total += mensual
                print(f"{nombre} 2025-{mes:02}: {mensual:,} filas")
        if not total:
            raise RuntimeError(f"La fuente {nombre} devolvió cero filas.")
        parcial.replace(destino / f"{nombre}.csv")

if __name__ == "__main__":
    argumentos = argparse.ArgumentParser(description=__doc__)
    argumentos.add_argument("destino", type=Path, nargs="?", default=Path("entradas"))
    descargar_todo(argumentos.parse_args().destino)

