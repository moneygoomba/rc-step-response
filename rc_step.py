"""Lab 01: ideal RC charging curve. Run: py -3.13 rc_step.py"""
import csv
import math
from pathlib import Path

R_OHM = 1000.0
C_F = 1e-6
VIN = 5.0
HERE = Path(__file__).resolve().parent

def volts(t, r=R_OHM, c=C_F, vin=VIN):
    if min(r, c) <= 0 or t < 0:
        raise ValueError("R and C must be positive, and t cannot be negative")
    return -vin * math.expm1(-t / (r * c))

def make_outputs(r=R_OHM, c=C_F, vin=VIN):
    if min(r, c, vin) <= 0:
        raise ValueError("Use positive R, C, and Vin for this lab")
    tau = r * c
    points = [(5 * tau * i / 250, volts(5 * tau * i / 250, r, c, vin))
              for i in range(251)]
    with (HERE / "rc_curve.csv").open("w", newline="", encoding="utf-8") as fp:
        writer = csv.writer(fp)
        writer.writerow(("time_s", "v_out_V"))
        writer.writerows((f"{t:.9g}", f"{v:.9g}") for t, v in points)
    xy = " ".join(f"{68 + 116*t/tau:.2f},{333 - 276*v/vin:.2f}"
                  for t, v in points)
    marks = []
    for i in range(6):
        x = 68 + 116*i
        y = 333 - 276*i/5
        marks.append(f'<path d="M{x} 57V333 M68 {y}H648" stroke="#243348"/>')
        marks.append(f'<text x="{x}" y="357" text-anchor="middle">{1000*tau*i:g}</text>')
        marks.append(f'<text x="56" y="{y+4}" text-anchor="end">{vin*i/5:g}</text>')
    y1 = 333 - 276*volts(tau,r,c,vin)/vin
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="700" height="400" viewBox="0 0 700 400">'
        '<rect width="700" height="400" rx="16" fill="#0d1522"/>'
        '<g fill="#dce8f5" font-family="Segoe UI, sans-serif" font-size="13">'
        '<text x="68" y="36" font-size="21">RC charging step response</text>'
        + "".join(marks)
        + '<path d="M68 57V333H648" fill="none" stroke="#8798ad"/>'
        + f'<polyline points="{xy}" stroke="#6ee7d8" stroke-width="3" fill="none"/>'
        + f'<circle cx="184" cy="{y1:.2f}" r="4" fill="#ffffff"/>'
        + f'<text x="195" y="{y1+19:.2f}">1 tau: {volts(tau,r,c,vin):.3f} V</text>'
        + '<text x="358" y="381" text-anchor="middle">Time (ms)</text>'
        + '<text x="18" y="202" transform="rotate(-90 18 202)">Output voltage (V)</text>'
        + '</g></svg>'
    )
    plot = HERE / "rc_curve.svg"
    plot.write_text(svg, encoding="utf-8")
    return plot

if __name__ == "__main__":
    tau = R_OHM * C_F
    assert volts(0) == 0
    assert math.isclose(volts(tau), 3.160602794, rel_tol=1e-9)
    assert volts(5*tau) > 0.99 * VIN
    plot = make_outputs()
    print(f"tau = {tau*1000:.3f} ms; Vout(1 tau) = {volts(tau):.4f} V; "
          f"Vout(5 tau) = {volts(5*tau):.4f} V")
    print(f"Wrote {plot.name} and rc_curve.csv")
