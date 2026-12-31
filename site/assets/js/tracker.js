// Production tracker dashboard. Reads data/projects/index.json (projects + channel list) and every
// data/projects/<id>.json, all built from projects/ by tools/build_site.py.
// All text goes in through textContent; links are built only from validated ids. No HTML from data.
"use strict";

(function () {
  const REPO = "https://github.com/keshavsingh3197/Keshav-AI-Skills/blob/main/";
  const ORDER = ["scheduled", "rendered", "needs voices", "storyboard + scenes", "to make", "idea"];
  const LABEL = { "scheduled": "Scheduled", "rendered": "Rendered, to check", "needs voices": "Needs voices",
                  "storyboard + scenes": "Written, to render", "to make": "To make", "idea": "Idea" };
  const MEANS = { "scheduled": "on YouTube, will publish by itself", "rendered": "video made, owner checks then schedule",
                  "needs voices": "waiting for the daily voice quota", "storyboard + scenes": "story written, not rendered yet",
                  "idea": "topic only" };
  const ID_RE = /^[a-z0-9][a-z0-9-]*$/;
  const VIDEO_RE = /^[A-Za-z0-9_-]{6,20}$/;
  const CHANNEL_RE = /^UC[A-Za-z0-9_-]{20,24}$/;
  const SAFE_PATH = /^[A-Za-z0-9._/-]+\.md$/;
  const FIRST_SHOWN = 8;
  const $ = (id) => document.getElementById(id);

  const P = {};            // project id -> tracker data
  let projects = [];       // [{id, name}]
  let channels = [];       // from projects/channels.json
  let current = null;
  let shown = new Set(ORDER);
  let showAllNext = false;

  function el(tag, cls, text) {
    const e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text !== undefined && text !== null) e.textContent = String(text);
    return e;
  }
  function link(text, href, cls) {
    const a = el("a", cls, text);
    a.href = href;
    if (/^https:/.test(href)) a.rel = "noopener";
    return a;
  }
  const slug = (s) => String(s).toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
  const badge = (status) => el("span", "tk-badge tk-" + slug(status), LABEL[status] || status);
  function istToday(offset) {
    const d = new Date(Date.now() + (offset || 0) * 86400000);
    return new Intl.DateTimeFormat("en-CA", { timeZone: "Asia/Kolkata" }).format(d);   // YYYY-MM-DD
  }
  function dayLabel(ymd) {
    const d = new Date(ymd + "T12:00:00+05:30");
    return d.toLocaleDateString("en-IN", { timeZone: "Asia/Kolkata", weekday: "short", day: "numeric", month: "short" });
  }
  function when(iso) {
    if (!iso) return "—";
    const d = new Date(iso);
    if (isNaN(d)) return String(iso);
    return d.toLocaleString("en-IN", { timeZone: "Asia/Kolkata", day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" });
  }
  function seriesKeys(d) {
    return Object.keys(d).filter((k) => Array.isArray(d[k]) && d[k].length && typeof d[k][0] === "object" && "status" in d[k][0]);
  }
  function seriesMeta(d, k) {
    const s = ((d.project || {}).series || {})[k];
    if (s && typeof s === "object") return { name: s.name || k, slot: s.slot || "", format: s.format || "" };
    return { name: s || k.replace(/_/g, " "), slot: "", format: "" };
  }
  function channelOf(d) {
    return (d.project || {}).channel || { name: (d.project || {}).name || "?" };
  }
  function channelIndex(name) {
    const i = channels.findIndex((c) => c.name === name);
    return i < 0 ? 9 : i;
  }
  function chChip(name, small) {
    return el("span", "tk-ch tk-ch" + channelIndex(name) + (small ? " tk-ch-sm" : ""), name);
  }
  function ytChannel(c) {
    return c && CHANNEL_RE.test(c.id || "") ? "https://www.youtube.com/channel/" + c.id : null;
  }
  function counts(d, key) {
    const c = {};
    (key ? [key] : seriesKeys(d)).forEach((k) => d[k].forEach((r) => { c[r.status] = (c[r.status] || 0) + 1; }));
    return c;
  }
  function bar(done, total, cls) {
    const b = el("div", "tk-mini" + (cls ? " " + cls : ""));
    const s = el("span");
    s.style.width = (total ? Math.round(100 * done / total) : 0) + "%";
    b.append(s);
    b.setAttribute("aria-hidden", "true");
    return b;
  }

  // ------------------------------------------------------------------ legend
  function drawLegend() {
    const ul = $("t-legend");
    ul.replaceChildren();
    ["scheduled", "rendered", "needs voices", "storyboard + scenes"].forEach((s) => {
      const li = el("li");
      li.append(badge(s), el("span", null, MEANS[s]));
      ul.append(li);
    });
  }

  // ------------------------------------------------------------------ channels
  function drawChannels() {
    const box = $("t-channels");
    box.replaceChildren();
    channels.forEach((c, i) => {
      const card = el("article", "tk-channel tk-ch" + i);
      const head = el("div", "tk-channel-head");
      head.append(el("span", "tk-avatar", (c.name || "?").trim().charAt(0)));
      const id = el("div");
      id.append(el("h3", null, c.name));
      const sub = el("div", "tk-channel-sub");
      const yt = ytChannel(c);
      if (yt) sub.append(link(c.handle || "YouTube", yt)); else sub.append(el("span", null, c.handle || ""));
      if (c.also_called) sub.append(el("span", null, "also called " + c.also_called));
      id.append(sub);
      head.append(id);
      card.append(head);
      if (c.content) card.append(el("p", "tk-channel-what", c.content));
      const ul = el("ul", "tk-slots");
      (c.slots || []).forEach((s) => {
        const li = el("li", "tk-slot");
        li.append(el("span", "tk-time", s.time));
        const mid = el("div", "tk-slot-mid");
        mid.append(el("b", null, s.series), el("span", "tk-dim", s.format || ""));
        const d = s.project && P[s.project];
        if (d && s.series_key && Array.isArray(d[s.series_key])) {
          const rows = d[s.series_key];
          const done = rows.filter((r) => r.status === "scheduled").length;
          const last = rows.filter((r) => r.status === "scheduled").map((r) => r.planned).sort().pop();
          mid.append(bar(done, rows.length), el("span", "tk-dim",
            done + " of " + rows.length + " scheduled" + (last ? " · on YouTube until " + dayLabel(last.slice(0, 10)) : "")));
          li.append(mid);
          const open = el("button", "btn tk-open", "Details");
          open.type = "button";
          open.addEventListener("click", () => { select(s.project); $("project").scrollIntoView(); });
          li.append(open);
        } else {
          mid.append(el("span", "tk-dim tk-elsewhere", "Tracked elsewhere: " + (s.tracked || "not in this repo")));
          li.append(mid);
        }
        ul.append(li);
      });
      card.append(ul);
      box.append(card);
    });
    if (!channels.length) box.append(el("p", "muted", "No channel list yet (projects/channels.json)."));
  }

  // ------------------------------------------------------------------ next 7 days
  function drawWeek() {
    const box = $("t-week");
    box.replaceChildren();
    const byDay = {};
    Object.keys(P).forEach((pid) => {
      const d = P[pid];
      const ch = channelOf(d).name;
      seriesKeys(d).forEach((k) => d[k].forEach((r) => {
        if (!r.planned) return;
        const day = r.planned.slice(0, 10);
        (byDay[day] = byDay[day] || []).push({ r, ch, series: seriesMeta(d, k).name, pid });
      }));
    });
    for (let i = 0; i < 7; i++) {
      const day = istToday(i);
      const items = (byDay[day] || []).sort((a, b) => a.r.planned.localeCompare(b.r.planned));
      const row = el("div", "tk-day" + (i === 0 ? " tk-today" : ""));
      const left = el("div", "tk-day-label");
      left.append(el("b", null, i === 0 ? "Today" : i === 1 ? "Tomorrow" : dayLabel(day).split(",")[0]), el("span", null, dayLabel(day)));
      const list = el("ul", "tk-day-items");
      items.forEach(({ r, ch, series }) => {
        const li = el("li", "tk-day-item" + (r.status === "scheduled" ? "" : " tk-warn"));
        li.append(el("span", "tk-time", r.planned.slice(11, 16)), chChip(ch, true),
                  el("span", "tk-dim", series), el("span", "tk-title", (r.n ? r.n + " · " : "") + (r.title || r.slug)), badge(r.status));
        list.append(li);
      });
      if (!items.length) list.append(el("li", "tk-dim", "Nothing planned in these trackers."));
      row.append(left, list);
      box.append(row);
    }
  }

  // ------------------------------------------------------------------ details
  function drawTabs() {
    const box = $("t-tabs");
    box.replaceChildren();
    projects.forEach((p) => {
      const d = P[p.id];
      const t = el("button", "chip tk-tab");
      t.type = "button";
      t.setAttribute("role", "tab");
      t.setAttribute("aria-selected", String(p.id === current));
      t.append(chChip(channelOf(d).name, true), el("span", null, (d.project || {}).name || p.id));
      t.addEventListener("click", () => select(p.id));
      box.append(t);
    });
  }

  function drawViewing(d) {
    const box = $("t-viewing");
    box.replaceChildren();
    const c = channelOf(d);
    const card = el("div", "tk-viewing-card tk-ch" + channelIndex(c.name));
    card.append(el("span", "tk-avatar", (c.name || "?").charAt(0)));
    const mid = el("div", "tk-viewing-mid");
    mid.append(el("span", "eyebrow", "Channel"), el("h3", null, c.name));
    const sub = el("div", "tk-channel-sub");
    const yt = ytChannel(c);
    if (yt) sub.append(link(c.handle || "YouTube", yt)); else if (c.handle) sub.append(el("span", null, c.handle));
    const p = d.project || {};
    sub.append(el("span", null, (p.name || "") + (p.skill ? " · made with " + p.skill : "")), el("span", null, "updated " + (d.updated || "?")));
    mid.append(sub);
    card.append(mid);
    const acts = el("div", "tk-viewing-acts");
    if (p.handoff && SAFE_PATH.test(p.handoff) && !p.handoff.includes("..")) acts.append(link("Hand-off guide", REPO + p.handoff, "btn"));
    acts.append(link("Raw JSON", "data/projects/" + current + ".json", "btn"));
    card.append(acts);
    box.append(card);
  }

  function drawTiles(d) {
    const c = counts(d);
    const total = Object.values(c).reduce((a, b) => a + b, 0);
    const box = $("t-tiles");
    box.replaceChildren();
    const all = el("div", "tk-tile");
    all.append(el("b", null, total), el("span", null, "videos in total"));
    box.append(all);
    ORDER.concat(Object.keys(c).filter((s) => !ORDER.includes(s))).forEach((s) => {
      if (!c[s]) return;
      const t = el("div", "tk-tile tk-" + slug(s));
      t.append(el("b", null, c[s]), el("span", null, LABEL[s] || s));
      box.append(t);
    });
    // Optional project summary (e.g. viral-2d-comedy): where the next batch starts and how much source is left.
    const s = d.summary || {};
    const nb = s.next_batch || {};
    if (nb.first_episode) {
      const t = el("div", "tk-tile");
      t.append(el("b", null, String(nb.first_episode)), el("span", null, "next batch" + (nb.first_publish ? ", from " + nb.first_publish : "")));
      box.append(t);
    }
    const pool = s.source_pool || {};
    if (typeof pool.left === "number") {
      const t = el("div", "tk-tile");
      t.append(el("b", null, String(pool.left)), el("span", null, "source clips left (" + (pool.left_27s_or_more || 0) + " are 27 s or longer)"));
      box.append(t);
    }
    $("t-progress").style.width = (total ? Math.round(100 * (c.scheduled || 0) / total) : 0) + "%";
  }

  function drawNext(d) {
    const ch = channelOf(d).name;
    const rows = [];
    seriesKeys(d).forEach((k) => d[k].forEach((r) => { if (r.status !== "scheduled") rows.push([k, r]); }));
    rows.sort((a, b) => String(a[1].planned || "~").localeCompare(String(b[1].planned || "~")));
    const ol = $("t-next");
    ol.replaceChildren();
    if (!rows.length) ol.append(el("li", "tk-done", "Everything is scheduled."));
    rows.slice(0, showAllNext ? rows.length : FIRST_SHOWN).forEach(([k, r]) => {
      const m = seriesMeta(d, k);
      const li = el("li", "tk-item");
      const top = el("div", "tk-item-top");
      top.append(el("span", "tk-n", r.n || ""), el("span", "tk-title", r.title || r.slug), badge(r.status));
      const meta = el("div", "tk-item-meta");
      meta.append(chChip(ch, true), el("span", null, m.name + (m.slot ? " · " + m.slot : "")),
                  el("span", null, "Publishes " + when(r.planned) + " IST"));
      li.append(top, meta);
      if (r.next) li.append(el("div", "tk-nextstep", "Next: " + r.next));
      ol.append(li);
    });
    const more = $("t-more");
    more.hidden = rows.length <= FIRST_SHOWN;
    more.textContent = showAllNext ? "Show fewer" : "Show all " + rows.length;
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
        drawSeries(P[current]);
      });
      box.append(b);
    });
  }

  function drawSeries(d) {
    const box = $("t-series");
    box.replaceChildren();
    const ch = channelOf(d).name;
    seriesKeys(d).forEach((k) => {
      const m = seriesMeta(d, k);
      const all = d[k];
      const rows = all.filter((r) => shown.has(r.status) || !ORDER.includes(r.status));
      const done = all.filter((r) => r.status === "scheduled").length;
      const card = el("div", "explorer tk-series");
      const head = el("div", "tk-series-head");
      if (m.slot) head.append(el("span", "tk-time tk-time-lg", m.slot.replace(" IST", "")));
      const title = el("div", "tk-series-title");
      title.append(el("h4", null, m.name));
      const sub = el("div", "tk-channel-sub");
      sub.append(el("span", null, "on"), chChip(ch, true));
      if (m.format) sub.append(el("span", null, m.format));
      title.append(sub);
      head.append(title);
      const score = el("div", "tk-series-score");
      score.append(el("b", null, done + " / " + all.length), el("span", null, "scheduled"), bar(done, all.length));
      head.append(score);
      card.append(head);

      const wrap = el("div", "tk-table-wrap");
      const table = el("table", "tk-table");
      const thead = el("thead");
      const hr = el("tr");
      ["#", "Title", "Publishes (IST)", "Status", "Next step", "YouTube"].forEach((h) => hr.append(el("th", null, h)));
      thead.append(hr);
      table.append(thead);
      const body = el("tbody");
      rows.forEach((r) => {
        const tr = el("tr");
        const t = el("td");
        t.append(el("div", null, r.title || r.slug));
        const extra = [r.title ? r.slug : "", r.lines ? r.lines + " voice lines" : "", r.length && r.length !== "-" ? r.length : ""]
          .filter(Boolean).join(" · ");
        if (extra) t.append(el("span", "tk-slug", extra));
        const st = el("td");
        st.append(badge(r.status));
        const yt = el("td");
        if (r.video_id && VIDEO_RE.test(r.video_id)) yt.append(link(r.video_id, "https://youtu.be/" + r.video_id));
        else yt.textContent = r.status === "scheduled" ? "on YouTube" : "—";
        tr.append(el("td", "tk-n", r.n || ""), t, el("td", "tk-when", when(r.planned)), st,
                  el("td", "tk-dim", r.status === "scheduled" ? "—" : (r.next || "")), yt);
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

  function drawSound(d) {
    const kinds = d.sound_kinds || {};
    $("t-sound-wrap").hidden = !Object.keys(kinds).length;
    const box = $("t-sound");
    box.replaceChildren();
    Object.keys(kinds).sort((a, b) => ((kinds[b] > 0) - (kinds[a] > 0)) || a.localeCompare(b)).forEach((k) => {
      const n = Number(kinds[k]) || 0;
      box.append(el("span", "tag " + (n ? "tk-have" : "tk-missing"), k + (n ? " · " + n : " · none")));
    });
  }

  function select(id) {
    if (!P[id]) return;
    current = id;
    showAllNext = false;
    history.replaceState(null, "", "?p=" + encodeURIComponent(id) + location.hash);
    const d = P[id];
    drawTabs(); drawViewing(d); drawTiles(d); drawNext(d); drawFilters(); drawSeries(d); drawSound(d);
  }

  function fail(msg) {
    const e = $("t-error");
    e.textContent = msg;
    e.hidden = false;
  }

  async function getJson(url) {
    const res = await fetch(url, { cache: "no-store" });
    if (!res.ok) throw new Error(url + " -> " + res.status);
    return res.json();
  }

  async function start() {
    drawLegend();
    $("t-more").addEventListener("click", () => { showAllNext = !showAllNext; drawNext(P[current]); });
    try {
      const idx = await getJson("data/projects/index.json");
      projects = (idx.projects || []).filter((p) => ID_RE.test(p.id));
      channels = Array.isArray(idx.channels) ? idx.channels : [];
      await Promise.all(projects.map((p) => getJson("data/projects/" + p.id + ".json").then((d) => { P[p.id] = d; })));
      projects = projects.filter((p) => P[p.id]);
      if (!projects.length) return fail("No project trackers yet. Add projects/<name>/tracker.json.");
      // order the tabs by channel order in channels.json
      projects.sort((a, b) => channelIndex(channelOf(P[a.id]).name) - channelIndex(channelOf(P[b.id]).name));
      const newest = projects.map((p) => P[p.id].updated || "").sort().pop();
      $("t-updated").textContent = "Trackers updated up to " + newest;
      drawChannels();
      drawWeek();
      const want = new URLSearchParams(location.search).get("p");
      select(projects.some((p) => p.id === want) ? want : projects[0].id);
    } catch (e) {
      console.error("tracker:", e);
      fail("Could not load the trackers. Open this page from the built site (python -m http.server), not as a file.");
    }
  }
  start();
})();
