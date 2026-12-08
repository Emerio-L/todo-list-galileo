#!/usr/bin/env python3
import csv
import html
import math
import statistics
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path


def usage():
    print("Uso: generate-jmeter-dashboard.py <archivo.jtl> <salida.html> <titulo>", file=sys.stderr)
    sys.exit(1)


def as_int(value, default=0):
    try:
        return int(float(value))
    except (TypeError, ValueError):
        return default


def as_bool(value):
    return str(value).strip().lower() == "true"


def percentile(values, pct):
    if not values:
        return 0
    ordered = sorted(values)
    index = (len(ordered) - 1) * (pct / 100)
    lower = math.floor(index)
    upper = math.ceil(index)
    if lower == upper:
        return ordered[int(index)]
    return ordered[lower] + (ordered[upper] - ordered[lower]) * (index - lower)


def fmt_ms(value):
    return f"{value:,.0f} ms"


def fmt_number(value):
    return f"{value:,.0f}"


def fmt_rate(value):
    return f"{value:,.2f}/s"


def fmt_pct(value):
    return f"{value:.2f}%"


def escape(value):
    return html.escape(str(value), quote=True)


def read_rows(jtl_path):
    with open(jtl_path, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        rows = []
        for row in reader:
            elapsed = as_int(row.get("elapsed"))
            timestamp = as_int(row.get("timeStamp"))
            label = row.get("label") or "Sin etiqueta"
            rows.append(
                {
                    "timestamp": timestamp,
                    "elapsed": elapsed,
                    "label": label,
                    "success": as_bool(row.get("success")),
                    "code": row.get("responseCode") or "N/A",
                    "message": row.get("responseMessage") or "",
                    "thread": row.get("threadName") or "",
                    "url": row.get("URL") or "",
                    "latency": as_int(row.get("Latency")),
                    "connect": as_int(row.get("Connect")),
                    "bytes": as_int(row.get("bytes")),
                    "sentBytes": as_int(row.get("sentBytes")),
                }
            )
        return rows


def metric_summary(rows):
    elapsed = [row["elapsed"] for row in rows]
    failed = [row for row in rows if not row["success"]]
    start = min((row["timestamp"] for row in rows if row["timestamp"]), default=0)
    end = max((row["timestamp"] + row["elapsed"] for row in rows if row["timestamp"]), default=start)
    duration_seconds = max((end - start) / 1000, 1)
    return {
        "samples": len(rows),
        "failures": len(failed),
        "error_pct": (len(failed) / len(rows) * 100) if rows else 0,
        "avg": statistics.mean(elapsed) if elapsed else 0,
        "min": min(elapsed) if elapsed else 0,
        "max": max(elapsed) if elapsed else 0,
        "p90": percentile(elapsed, 90),
        "p95": percentile(elapsed, 95),
        "p99": percentile(elapsed, 99),
        "throughput": len(rows) / duration_seconds,
        "duration_seconds": duration_seconds,
        "start": start,
        "end": end,
    }


def endpoint_metrics(rows):
    groups = defaultdict(list)
    for row in rows:
        groups[row["label"]].append(row)

    metrics = []
    for label, items in sorted(groups.items()):
        summary = metric_summary(items)
        metrics.append((label, summary))
    return metrics


def status_class(error_pct):
    if error_pct == 0:
        return "ok"
    if error_pct < 5:
        return "warn"
    return "bad"


def bar_width(value, maximum):
    if maximum <= 0:
        return 0
    return max(4, min(100, (value / maximum) * 100))


def time_label(timestamp):
    if not timestamp:
        return "N/A"
    return datetime.fromtimestamp(timestamp / 1000).strftime("%Y-%m-%d %H:%M:%S")


def render_endpoint_rows(metrics):
    max_avg = max((summary["avg"] for _, summary in metrics), default=1)
    rows = []
    for label, summary in metrics:
        cls = status_class(summary["error_pct"])
        rows.append(
            f"""
            <tr>
              <td><strong>{escape(label)}</strong></td>
              <td>{fmt_number(summary["samples"])}</td>
              <td><span class="pill {cls}">{fmt_pct(summary["error_pct"])}</span></td>
              <td>{fmt_ms(summary["avg"])}</td>
              <td>{fmt_ms(summary["p90"])}</td>
              <td>{fmt_ms(summary["p95"])}</td>
              <td>{fmt_ms(summary["max"])}</td>
              <td>
                <div class="bar-track"><div class="bar" style="width:{bar_width(summary["avg"], max_avg):.1f}%"></div></div>
              </td>
            </tr>
            """
        )
    return "\n".join(rows)


def render_code_rows(rows):
    codes = Counter(row["code"] for row in rows)
    total = max(len(rows), 1)
    output = []
    for code, count in sorted(codes.items()):
        output.append(
            f"""
            <tr>
              <td><strong>{escape(code)}</strong></td>
              <td>{fmt_number(count)}</td>
              <td>{fmt_pct(count / total * 100)}</td>
            </tr>
            """
        )
    return "\n".join(output)


def render_slowest_rows(rows):
    output = []
    for row in sorted(rows, key=lambda item: item["elapsed"], reverse=True)[:10]:
        cls = "ok" if row["success"] else "bad"
        output.append(
            f"""
            <tr>
              <td>{escape(row["label"])}</td>
              <td>{fmt_ms(row["elapsed"])}</td>
              <td><span class="pill {cls}">{escape(row["code"])}</span></td>
              <td>{escape(row["message"])}</td>
            </tr>
            """
        )
    return "\n".join(output)


def render_error_rows(rows):
    errors = [row for row in rows if not row["success"]]
    if not errors:
        return """<tr><td colspan="4" class="empty">No se registraron errores.</td></tr>"""
    output = []
    for row in errors[:20]:
        output.append(
            f"""
            <tr>
              <td>{escape(row["label"])}</td>
              <td>{escape(row["code"])}</td>
              <td>{escape(row["message"])}</td>
              <td>{fmt_ms(row["elapsed"])}</td>
            </tr>
            """
        )
    return "\n".join(output)


def render_latency_points(rows):
    points = sorted(rows, key=lambda row: row["timestamp"])
    if not points:
        return ""
    sampled = points
    if len(points) > 80:
        step = math.ceil(len(points) / 80)
        sampled = points[::step]
    values = [row["elapsed"] for row in sampled]
    maximum = max(values) or 1
    width = 900
    height = 220
    coords = []
    for index, value in enumerate(values):
        x = 0 if len(values) == 1 else index * (width / (len(values) - 1))
        y = height - (value / maximum * (height - 20)) - 10
        coords.append(f"{x:.1f},{y:.1f}")
    circles = "\n".join(
        f'<circle cx="{coord.split(",")[0]}" cy="{coord.split(",")[1]}" r="3" />'
        for coord in coords
    )
    return f"""
    <svg viewBox="0 0 {width} {height}" class="line-chart" role="img" aria-label="Grafica de latencia">
      <polyline points="{' '.join(coords)}" />
      {circles}
    </svg>
    """


def render_html(rows, output_path, title):
    summary = metric_summary(rows)
    metrics = endpoint_metrics(rows)
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    health = "Excelente" if summary["error_pct"] == 0 else "Revisar errores"
    health_class = status_class(summary["error_pct"])

    document = f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <style>
    :root {{
      --bg: #f6f7fb;
      --panel: #ffffff;
      --ink: #172033;
      --muted: #657084;
      --line: #dfe4ee;
      --brand: #2554d6;
      --brand-2: #10a37f;
      --warn: #b7791f;
      --bad: #c2410c;
      --shadow: 0 14px 34px rgba(23, 32, 51, 0.08);
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      background: var(--bg);
      color: var(--ink);
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      line-height: 1.45;
    }}
    header {{
      background: #111827;
      color: #fff;
      padding: 34px 40px;
      border-bottom: 5px solid var(--brand-2);
    }}
    main {{
      max-width: 1180px;
      margin: 0 auto;
      padding: 28px 22px 48px;
    }}
    h1, h2 {{ margin: 0; letter-spacing: 0; }}
    h1 {{ font-size: 32px; font-weight: 760; }}
    h2 {{ font-size: 20px; margin-bottom: 16px; }}
    .subhead {{
      color: #cbd5e1;
      margin-top: 8px;
      display: flex;
      flex-wrap: wrap;
      gap: 14px;
      font-size: 14px;
    }}
    .grid {{
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 14px;
      margin-bottom: 24px;
    }}
    .card, section {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
      box-shadow: var(--shadow);
    }}
    .card {{ padding: 18px; }}
    .label {{
      color: var(--muted);
      font-size: 12px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0;
    }}
    .value {{
      font-size: 28px;
      font-weight: 780;
      margin-top: 8px;
    }}
    .hint {{ color: var(--muted); font-size: 13px; margin-top: 3px; }}
    section {{
      padding: 22px;
      margin-top: 18px;
      overflow-x: auto;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      min-width: 760px;
    }}
    th {{
      text-align: left;
      color: var(--muted);
      font-size: 12px;
      text-transform: uppercase;
      letter-spacing: 0;
      border-bottom: 1px solid var(--line);
      padding: 10px 8px;
      white-space: nowrap;
    }}
    td {{
      padding: 12px 8px;
      border-bottom: 1px solid #edf1f7;
      vertical-align: middle;
    }}
    tr:last-child td {{ border-bottom: 0; }}
    .pill {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      min-width: 64px;
      height: 28px;
      border-radius: 999px;
      padding: 0 10px;
      font-size: 12px;
      font-weight: 760;
      background: #e8eefc;
      color: var(--brand);
    }}
    .pill.ok {{ background: #dcfce7; color: #166534; }}
    .pill.warn {{ background: #fef3c7; color: var(--warn); }}
    .pill.bad {{ background: #ffedd5; color: var(--bad); }}
    .bar-track {{
      height: 10px;
      width: 100%;
      background: #edf1f7;
      border-radius: 999px;
      overflow: hidden;
    }}
    .bar {{
      height: 100%;
      background: linear-gradient(90deg, var(--brand), var(--brand-2));
      border-radius: 999px;
    }}
    .line-chart {{
      width: 100%;
      min-width: 760px;
      height: 240px;
      background: #fbfcff;
      border: 1px solid var(--line);
      border-radius: 8px;
    }}
    .line-chart polyline {{
      fill: none;
      stroke: var(--brand);
      stroke-width: 4;
      stroke-linejoin: round;
      stroke-linecap: round;
    }}
    .line-chart circle {{ fill: var(--brand-2); }}
    .summary {{
      display: grid;
      grid-template-columns: 1.4fr 1fr;
      gap: 18px;
      align-items: start;
    }}
    .empty {{
      color: var(--muted);
      text-align: center;
      padding: 28px;
    }}
    footer {{
      color: var(--muted);
      font-size: 13px;
      padding: 20px 0 0;
    }}
    @media (max-width: 900px) {{
      header {{ padding: 28px 22px; }}
      .grid {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
      .summary {{ grid-template-columns: 1fr; }}
    }}
    @media (max-width: 560px) {{
      .grid {{ grid-template-columns: 1fr; }}
      h1 {{ font-size: 26px; }}
    }}
  </style>
</head>
<body>
  <header>
    <h1>{escape(title)}</h1>
    <div class="subhead">
      <span>Generado: {escape(generated_at)}</span>
      <span>Inicio: {escape(time_label(summary["start"]))}</span>
      <span>Duracion: {summary["duration_seconds"]:.1f} s</span>
      <span>Estado: <strong>{escape(health)}</strong></span>
    </div>
  </header>
  <main>
    <div class="grid">
      <div class="card">
        <div class="label">Peticiones</div>
        <div class="value">{fmt_number(summary["samples"])}</div>
        <div class="hint">Samples ejecutados</div>
      </div>
      <div class="card">
        <div class="label">Error %</div>
        <div class="value"><span class="pill {health_class}">{fmt_pct(summary["error_pct"])}</span></div>
        <div class="hint">{fmt_number(summary["failures"])} fallidas</div>
      </div>
      <div class="card">
        <div class="label">Promedio</div>
        <div class="value">{fmt_ms(summary["avg"])}</div>
        <div class="hint">Tiempo de respuesta</div>
      </div>
      <div class="card">
        <div class="label">Throughput</div>
        <div class="value">{fmt_rate(summary["throughput"])}</div>
        <div class="hint">Peticiones por segundo</div>
      </div>
    </div>

    <div class="grid">
      <div class="card">
        <div class="label">Minimo</div>
        <div class="value">{fmt_ms(summary["min"])}</div>
      </div>
      <div class="card">
        <div class="label">P90</div>
        <div class="value">{fmt_ms(summary["p90"])}</div>
      </div>
      <div class="card">
        <div class="label">P95</div>
        <div class="value">{fmt_ms(summary["p95"])}</div>
      </div>
      <div class="card">
        <div class="label">Maximo</div>
        <div class="value">{fmt_ms(summary["max"])}</div>
      </div>
    </div>

    <section>
      <h2>Latencia Durante La Prueba</h2>
      {render_latency_points(rows)}
    </section>

    <section>
      <h2>Resumen Por Endpoint</h2>
      <table>
        <thead>
          <tr>
            <th>Endpoint</th>
            <th>Samples</th>
            <th>Error %</th>
            <th>Average</th>
            <th>P90</th>
            <th>P95</th>
            <th>Max</th>
            <th>Comparacion</th>
          </tr>
        </thead>
        <tbody>
          {render_endpoint_rows(metrics)}
        </tbody>
      </table>
    </section>

    <div class="summary">
      <section>
        <h2>Codigos HTTP</h2>
        <table>
          <thead><tr><th>Codigo</th><th>Cantidad</th><th>Porcentaje</th></tr></thead>
          <tbody>{render_code_rows(rows)}</tbody>
        </table>
      </section>

      <section>
        <h2>Peticiones Mas Lentas</h2>
        <table>
          <thead><tr><th>Endpoint</th><th>Tiempo</th><th>Codigo</th><th>Mensaje</th></tr></thead>
          <tbody>{render_slowest_rows(rows)}</tbody>
        </table>
      </section>
    </div>

    <section>
      <h2>Errores</h2>
      <table>
        <thead><tr><th>Endpoint</th><th>Codigo</th><th>Mensaje</th><th>Tiempo</th></tr></thead>
        <tbody>{render_error_rows(rows)}</tbody>
      </table>
    </section>

    <footer>
      Reporte generado desde el archivo JTL de JMeter. Para comparar ejecuciones, conserva las carpetas dentro de jmeter/reports.
    </footer>
  </main>
</body>
</html>
"""
    Path(output_path).write_text(document, encoding="utf-8")


def main():
    if len(sys.argv) != 4:
        usage()

    jtl_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2])
    title = sys.argv[3]

    if not jtl_path.exists():
        print(f"Error: no existe el archivo {jtl_path}", file=sys.stderr)
        sys.exit(1)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    rows = read_rows(jtl_path)
    render_html(rows, output_path, title)
    print(f"Reporte visual generado: {output_path}")


if __name__ == "__main__":
    main()
