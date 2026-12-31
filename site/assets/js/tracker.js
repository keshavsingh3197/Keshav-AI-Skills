// Production tracker dashboard. Reads data/projects/index.json and data/projects/<id>.json (built from
// projects/<id>/tracker.json by tools/build_site.py). All text goes in through textContent: no HTML from data.
"use strict";

(function () {
  const REPO = "https://github.com/keshavsingh3197/Keshav-AI-Skills/blob/main/";
  const ORDER = ["scheduled", "rendered", "needs voices", "storyboard + scenes", "to make", "idea"];
  const LABEL = { "scheduled": "Scheduled", "rendered": "Rendered, to check", "needs voices": "Needs voices",
                  "storyboard + scenes": "Written, to render", "to make": "To make", "idea": "Idea" };
  const ID_RE = /^[a-z0-9][a-z0-9-]*$/;
  const VIDEO_RE = /^[A-Za-z0-9_-]{6,20}$/;
  const $ = (id) => document.getElementById(id);
  let data = null;
  let shown = new Set(ORDER);

  function el(tag, cls, text) {
    const e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text !== undefined && text !== null) e.textContent = String(text);
    return e;
  }
  const slug = (s) => String(s).toLowerCase().replace(/[^a-z0-9]+/g, "-");
  function badge(status) {
    return el("span", "tk-badge tk-" + slug(status), LABEL[status] || status);
  }
  function when(iso) {
    if (!iso) return "—";
    const d = new Date(iso);
    if (isNaN(d)) return String(iso);
    return d.toLocaleString("en-IN", { timeZone: "Asia/Kolkata", day: "numeric", month: "short", year: "numeric",
                                       hour: "2-digit", minute: "2-digit" }) + " IST";
  }
  // every list of objects that carry a status is a series
  function seriesOf(d) {
    return Object.keys(d).filter((k) => Array.isArray(d[k]) && d[k].length && typeof d[k][0] === "object" && "status" in d[k][0]);
  }
  function seriesName(k) {
    const named = (data.project && data.project.series) || {};
    return named[k] || k.replace(/_/g, " ");
  }

  function drawTiles() {
    const counts = {};
    let total = 0;
    seriesOf(data).forEach((k) => data[k].forEach((r) => { counts[r.status] = (counts[r.status] || 0) + 1; total++; }));
    const box = $("t-tiles");
    box.replaceChildren();
    const all = el("div", "tk-tile");
    all.append(el("b", null, total), el("span", null, "Total"));
    box.append(all);
    ORDER.concat(Object.keys(counts).filter((s) => !ORDER.includes(s))).forEach((s) => {
      if (!counts[s]) return;
      const t = el("div", "tk-tile tk-" + slug(s));
      t.append(el("b", null, counts[s]), el("span", null, LABEL[s] || s));
      box.append(t);
    });
    $("t-progress").style.width = (total ? Math.round(100 * (counts["scheduled"] || 0) / total) : 0) + "%";
  }

  function drawNext() {
    const rows = [];
    seriesOf(data).forEach((k) => data[k].forEach((r) => { if (r.status !== "scheduled") rows.push([k, r]); }));
    rows.sort((a, b) => String(a[1].planned || "~").localeCompare(String(b[1].planned || "~")));
    const ol = $("t-next");
    ol.replaceChildren();
    if (!rows.length) { ol.append(el("li", "tk-done", "Everything is scheduled.")); return; }
    rows.forEach(([k, r]) => {
      const li = el("li", "tk-item");
      const top = el("div", "tk-item-top");
      top.append(el("span", "tk-n", r.n || ""), el("span", "tk-title", r.title || r.slug), badge(r.status));
      const meta = el("div", "tk-item-meta");
      meta.append(el("span", null, seriesName(k)), el("span", null, "Planned: " + when(r.planned)));
      if (r.next) meta.append(el("span", "tk-nextstep", "Next: " + r.next));
      li.append(top, meta);
      ol.append(li);
    });
  }

  function drawSeries() {
    const box = $("t-series");
    box.replaceChildren();
    seriesOf(data).forEach((k) => {
      const rows = data[k].filter((r) => shown.has(r.status) || !ORDER.includes(r.status));
      const card = el("div", "explorer tk-series");
      const done = data[k].filter((r) => r.status === "scheduled").length;
      card.append(el("h3", null, seriesName(k) + "  ·  " + done + " / " + data[k].length + " scheduled"));
      const wrap = el("div", "tk-table-wrap");
      const table = el("table", "tk-table");
      const head = el("tr");
      ["#", "Title", "Planned", "Status", "Voice lines", "YouTube"].forEach((h) => head.append(el("th", null, h)));
      const thead = el("thead");
      thead.append(head);
      table.append(thead);
      const body = el("tbody");
      rows.forEach((r) => {
        const tr = el("tr");
        const title = el("td");
        title.append(el("div", null, r.title || r.slug));
        if (r.title) title.append(el("code", "tk-slug", r.slug));
        const st = el("td");
        st.append(badge(r.status));
        const yt = el("td");
        if (r.video_id && VIDEO_RE.test(r.video_id)) {
          const a = el("a", null, r.video_id);
          a.href = "https://youtu.be/" + r.video_id;
          a.rel = "noopener";
          yt.append(a);
        } else yt.textContent = "—";
        tr.append(el("td", "tk-n", r.n || ""), title, el("td", "tk-when", when(r.planned)), st,
                  el("td", null, r.lines ? r.lines + (r.voice_model ? " · " + r.voice_model.replace("gemini-", "") : "") : "—"), yt);
        body.append(tr);
      });
      if (!rows.length) {
        const tr = el("tr");
        const td = el("td", "tk-done", "Nothing with the chosen statuses.");
        td.colSpan = 6;
        tr.append(td);
        body.append(tr);
      }
      table.append(body);
      wrap.append(table);
      card.append(wrap);
      box.append(card);
    });
  }

  function drawFilters() {
    const box = $("t-filters");
    box.replaceChildren();
    ORDER.forEach((s) => {
      const b = el("button", "chip", LABEL[s]);
      b.type = "button";
      b.setAttribute("aria-pressed", String(shown.has(s)));
      b.addEventListener("click", () => {
        if (shown.has(s)) shown.delete(s); else shown.add(s);
        b.setAttribute("aria-pressed", String(shown.has(s)));
        drawSeries();
      });
      box.append(b);
    });
  }

  function drawSound() {
    const box = $("t-sound");
    box.replaceChildren();
    const kinds = data.sound_kinds || {};
    Object.keys(kinds).sort((a, b) => (kinds[a] > 0) - (kinds[b] > 0) || a.localeCompare(b)).forEach((k) => {
      const n = Number(kinds[k]) || 0;
      box.append(el("span", "tag " + (n ? "tk-have" : "tk-missing"), k + (n ? " · " + n : " · none")));
    });
    if (!Object.keys(kinds).length) box.append(el("span", "muted", "No sound folders in this project."));
  }

  function draw(id) {
    const p = data.project || {};
    document.title = (p.name || id) + " · Production tracker";
    $("t-name").textContent = p.name || id;
    $("t-updated").textContent = "Updated " + (data.updated || "?");
    const ho = $("t-handoff");
    if (p.handoff && /^[A-Za-z0-9._/-]+\.md$/.test(p.handoff) && !p.handoff.includes("..")) {
      ho.href = REPO + p.handoff;
      ho.hidden = false;
    } else ho.hidden = true;
    const raw = $("t-raw");
    raw.href = "data/projects/" + id + ".json";
    raw.hidden = false;
    drawTiles(); drawNext(); drawFilters(); drawSeries(); drawSound();
  }

  function fail(msg) {
    const e = $("t-error");
    e.textContent = msg;
    e.hidden = false;
    $("t-name").textContent = "Tracker not available";
  }

  async function load(id) {
    if (!ID_RE.test(id)) return fail("Unknown project.");
    const res = await fetch("data/projects/" + id + ".json", { cache: "no-store" });
    if (!res.ok) return fail("Could not load the tracker for " + id + ".");
    data = await res.json();
    draw(id);
  }

  async function start() {
    try {
      const res = await fetch("data/projects/index.json", { cache: "no-store" });
      if (!res.ok) return fail("No project trackers were published with this build.");
      const list = ((await res.json()).projects || []).filter((p) => ID_RE.test(p.id));
      if (!list.length) return fail("No project trackers yet. Add projects/<name>/tracker.json.");
      const want = new URLSearchParams(location.search).get("p");
      const first = list.some((p) => p.id === want) ? want : list[0].id;
      if (list.length > 1) {
        const pick = $("t-pick");
        list.forEach((p) => { const o = el("option", null, p.name); o.value = p.id; pick.append(o); });
        pick.value = first;
        pick.addEventListener("change", () => {
          history.replaceState(null, "", "?p=" + encodeURIComponent(pick.value));
          load(pick.value).catch((e) => { console.error("tracker:", e); fail("Could not load that tracker."); });
        });
        $("t-pick-wrap").hidden = false;
      }
      await load(first);
    } catch (e) {
      console.error("tracker:", e);
      fail("Could not load the tracker. Open this page from the built site (python -m http.server), not as a file.");
    }
  }
  start();
})();
