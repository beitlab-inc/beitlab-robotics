// Beitlab Robotics site: theme toggle, menus, copy buttons, heading anchors, TOC highlight, video chapters, click-to-load films.
(function () {
  "use strict";
  var root = document.documentElement;

  var minutes = document.getElementById("gpu-minutes");
  var cost = document.getElementById("gpu-cost");
  if (minutes && cost) {
    function updateCost() {
      var time = minutes.valueAsNumber;
      minutes.setAttribute("aria-valuetext", time + " minutes");
      var credits = time * 5;
      var price = document.createElement("span");
      price.textContent = "$" + (credits / 100).toFixed(2) + " pay as you go";
      cost.replaceChildren(time + " min = " + credits + " credits", price);
    }
    minutes.addEventListener("input", updateCost);
    updateCost();
  }

  function store(key, value) { try { localStorage.setItem(key, value); } catch (e) { /* private mode */ } }

  var themeBtn = document.querySelector(".theme-toggle");
  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      var current = root.dataset.theme ||
        (window.matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark");
      var next = current === "light" ? "dark" : "light";
      root.dataset.theme = next;
      store("bl-theme", next);
    });
  }

  function toggler(button, panel) {
    if (!button || !panel) return;
    panel.addEventListener("click", function (event) {
      if (event.target.closest("a")) {
        panel.classList.remove("open");
        button.setAttribute("aria-expanded", "false");
      }
    });
    button.addEventListener("click", function () {
      var open = panel.classList.toggle("open");
      button.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }
  toggler(document.querySelector(".nav-toggle"), document.getElementById("site-nav"));
  toggler(document.querySelector(".side-toggle"), document.getElementById("docs-nav"));

  // Copy buttons on code blocks (prompt markers and comments are left out).
  document.querySelectorAll("pre").forEach(function (pre) {
    var btn = document.createElement("button");
    btn.className = "copy";
    btn.type = "button";
    btn.textContent = "Copy";
    btn.addEventListener("click", function () {
      var clone = pre.querySelector("code").cloneNode(true);
      clone.querySelectorAll(".p, .c").forEach(function (n) { n.remove(); });
      var text = clone.textContent.replace(/\n{2,}/g, "\n").trim();
      var done = function () { btn.textContent = "Copied"; setTimeout(function () { btn.textContent = "Copy"; }, 1400); };
      if (navigator.clipboard) navigator.clipboard.writeText(text).then(done, function () {});
    });
    pre.appendChild(btn);
  });

  // Hover anchors on headings with ids.
  document.querySelectorAll(".prose h2[id], .prose h3[id]").forEach(function (h) {
    var a = document.createElement("a");
    a.className = "anchor";
    a.href = "#" + h.id;
    a.setAttribute("aria-label", "Link to this section");
    a.textContent = "#";
    h.appendChild(a);
  });

  // Highlight the current section in "On this page".
  var tocLinks = Array.prototype.slice.call(document.querySelectorAll(".toc a"));
  if (tocLinks.length && "IntersectionObserver" in window) {
    var byId = {};
    tocLinks.forEach(function (a) { byId[a.getAttribute("href").slice(1)] = a; });
    var visible = {};
    var obs = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { visible[e.target.id] = e.isIntersecting; });
      var first = tocLinks.find(function (a) { return visible[a.getAttribute("href").slice(1)]; });
      if (first) {
        tocLinks.forEach(function (a) { a.classList.toggle("active", a === first); });
      }
    }, { rootMargin: "-70px 0px -65% 0px" });
    Object.keys(byId).forEach(function (id) {
      var h = document.getElementById(id);
      if (h) obs.observe(h);
    });
  }

  // Video chapters: <button data-seek="SECONDS" data-video="ID">.
  document.querySelectorAll("[data-seek]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var video = document.getElementById(btn.dataset.video);
      if (!video) return;
      video.currentTime = parseFloat(btn.dataset.seek);
      video.play().catch(function () {});
      video.scrollIntoView({ block: "center", behavior: "smooth" });
    });
  });
  document.querySelectorAll("video[data-chapters]").forEach(function (video) {
    var buttons = Array.prototype.slice.call(document.querySelectorAll('.chapters [data-video="' + video.id + '"]'));
    video.addEventListener("timeupdate", function () {
      var t = video.currentTime, current = null;
      buttons.forEach(function (b) { if (parseFloat(b.dataset.seek) <= t + 0.2) current = b; });
      buttons.forEach(function (b) { b.classList.toggle("active", b === current); });
    });
  });

  // Films on YouTube, click to load: <div class="film yt" data-youtube-id="ID" data-title="...">.
  // The poster is a local image. No request goes to YouTube until play is clicked; the player then
  // comes from youtube-nocookie.com. An id that is still a placeholder keeps "Film coming soon".
  document.querySelectorAll(".film.yt[data-youtube-id]").forEach(function (film) {
    var id = film.dataset.youtubeId || "";
    var play = film.querySelector(".yt-play");
    if (!/^[A-Za-z0-9_-]{11}$/.test(id) || !play) return;
    film.classList.add("ready");
    play.hidden = false;
    play.addEventListener("click", function () {
      var frame = document.createElement("iframe");
      frame.src = "https://www.youtube-nocookie.com/embed/" + id + "?autoplay=1&rel=0&modestbranding=1";
      frame.title = film.dataset.title || "Video";
      frame.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
      frame.allowFullscreen = true;
      frame.referrerPolicy = "strict-origin-when-cross-origin";
      film.classList.add("playing");
      film.replaceChildren(frame);
      frame.focus();
    });
  });

  // Homepage: one CAD orbit, frame chosen by scroll position.
  var orbit = document.querySelector(".orbit");
  var canvas = document.getElementById("orbit-canvas");
  if (orbit && canvas && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    var count = parseInt(canvas.dataset.count, 10);
    var src = canvas.dataset.src;
    var beats = Array.prototype.slice.call(orbit.querySelectorAll(".orbit-beat"));
    var frames = new Array(count);
    var shown = -1;
    var ctx = canvas.getContext("2d", { alpha: true });
    // Where the robot sits inside every frame. The rest of the frame is empty.
    var box = { x: 0.25, y: 0.115, w: 0.50, h: 0.80 };

    function pad(i) { return (i < 10 ? "0" : "") + i; }
    function headerH() {
      var v = getComputedStyle(document.documentElement).getPropertyValue("--header-h");
      var n = parseFloat(v);
      return n || 64;
    }
    function textBottom() {
      var panel = orbit.querySelector(".orbit-panel");
      var bottom = 0;
      // The buttons sit at the foot of the stage, so only the headline and the line under it
      // reserve space. Otherwise the robot shrinks to fit the tallest beat on every frame.
      beats.forEach(function (b) {
        var line = b.querySelector("p");
        if (line) bottom = Math.max(bottom, line.offsetTop + line.offsetHeight);
      });
      return Math.min(panel.clientHeight * 0.34, bottom + 18);
    }
    function progress() {
      var travel = orbit.offsetHeight - orbit.querySelector(".orbit-sticky").offsetHeight;
      if (travel <= 0) return 0;
      var y = headerH() - orbit.getBoundingClientRect().top;
      return Math.min(1, Math.max(0, y / travel));
    }
    function paint(i) {
      var img = frames[i];
      if (!img) {
        for (var d = 1; d < count; d++) {
          if (frames[i - d]) { img = frames[i - d]; break; }
          if (frames[i + d]) { img = frames[i + d]; break; }
        }
      }
      if (!img) return;
      var dpr = Math.min(window.devicePixelRatio || 1, 2);
      var w = canvas.clientWidth, h = canvas.clientHeight;
      var pw = Math.round(w * dpr), ph = Math.round(h * dpr);
      if (canvas.width !== pw || canvas.height !== ph) {
        canvas.width = pw;
        canvas.height = ph;
      }
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, w, h);
      // Fit the robot, not the empty frame, into the space under the type.
      var top = textBottom(), avail = h - top - 76;
      var scale = Math.min((w * 0.94) / (box.w * img.width), avail / (box.h * img.height));
      var dw = img.width * scale, dh = img.height * scale;
      var x = (w - box.w * dw) / 2 - box.x * dw;
      var y = top - box.y * dh;
      var sx = x + dw * 0.5, sy = y + dh * 0.9, rad = dw * 0.2;
      var shade = ctx.createRadialGradient(sx, sy, rad * 0.15, sx, sy, rad);
      shade.addColorStop(0, "rgba(0, 0, 0, 0.38)");
      shade.addColorStop(1, "rgba(0, 0, 0, 0)");
      ctx.fillStyle = shade;
      ctx.beginPath();
      ctx.ellipse(sx, sy, rad, Math.max(10, dh * 0.028), 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.drawImage(img, x, y, dw, dh);
      shown = i;
    }
    var live = null; // the 3D robot once it is running; otherwise the pre-rendered frames paint
    function update() {
      var p = progress();
      if (live) {
        live.setProgress(p);
      } else {
        var i = Math.round(p * (count - 1));
        if (i !== shown || canvas.width === 0) paint(i);
      }
      var active = 0;
      beats.forEach(function (b, i) {
        if (p >= parseFloat(b.dataset.start)) active = i;
      });
      beats.forEach(function (b, i) {
        var on = i === active;
        b.style.opacity = on ? "1" : "0";
        b.classList.toggle("on", on);
        if (on) b.removeAttribute("inert"); else b.setAttribute("inert", "");
      });
    }
    // Fallback: the 60 pre-rendered CAD frames, for browsers without WebGL.
    function startFrames() {
      orbit.classList.remove("is-3d");
      for (var n = 0; n < count; n++) {
        (function (n) {
          var img = new Image();
          img.onload = function () {
            frames[n] = img;
            if (!orbit.classList.contains("is-ready") && n === 0) {
              orbit.classList.add("is-ready");
              update();
            } else if (n === shown || shown < 0) {
              paint(Math.max(shown, 0));
            }
          };
          img.src = src + pad(n) + ".png";
        })(n);
      }
    }
    var ticking = false;
    function onScroll() {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(function () { ticking = false; update(); });
    }
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", function () {
      shown = -1;
      if (live) live.resize();
      onScroll();
    });

    // Preferred: the live robot. The head follows the pointer; scroll turns the camera around it
    // while the legs squat. Anything that goes wrong drops back to the frames.
    function start3d() {
      var base = canvas.dataset.robot;
      var gl = document.createElement("canvas");
      gl.id = "orbit-gl";
      gl.setAttribute("aria-hidden", "true");
      canvas.parentNode.insertBefore(gl, canvas);
      orbit.classList.add("is-3d");
      function fail() {
        live = null;
        if (gl.parentNode) gl.parentNode.removeChild(gl);
        startFrames();
        update();
      }
      // The canvas must be laid out before the module measures it.
      orbit.classList.add("is-ready");
      var url = new URL(canvas.dataset.module, document.baseURI).href;
      var load;
      try { load = new Function("u", "return import(u)"); } catch (e) { load = null; }
      (load ? load(url) : Promise.reject(new Error("no dynamic import"))).then(function (mod) {
        return mod.start({
          canvas: gl,
          base: new URL(base, document.baseURI).href,
          progress: progress,
          layout: function () { return { top: textBottom(), bottom: 76 }; },
          onLost: fail
        });
      }).then(function (robot) {
        live = robot;
        update();
      }).catch(function (err) {
        if (window.console) console.warn("3D robot unavailable, using frames", err);
        orbit.classList.remove("is-ready");
        fail();
      });
    }
    if (canvas.dataset.robot && canvas.dataset.module && !(navigator.connection && navigator.connection.saveData)) {
      start3d();
    } else {
      startFrames();
    }
    update();
  }
})();

// Diagrams (docs): a figure.diagram holds its source in <script type="text/x-diagram"> and a <pre> text version
// (kept for the .md copies and without JavaScript). The source is lines of
//   id: Label | description | #link | kind        a node (kind: client, service, runner, store, external, stage)
//   a, b -> c -> d : label                        edges (a chain; every edge of the line gets the label)
//   @cascade                                      selecting a node marks everything downstream (what reruns)
// It is drawn as an SVG in the site's colours: columns by depth, rows ordered to cut crossings, long edges
// routed through the columns they cross. Select a node (hover, focus, tap) to follow its connections.
(function () {
  "use strict";
  var figures = document.querySelectorAll("figure.diagram");
  if (!figures.length) return;
  var NS = "http://www.w3.org/2000/svg";
  var NODE_H = 38, ROW_GAP = 14, COL_GAP = 64, PAD = 10, DUMMY_H = 6;
  var ruler = document.createElement("canvas").getContext("2d");

  function svg(tag, attrs, parent) {
    var el = document.createElementNS(NS, tag);
    for (var k in attrs) el.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(el);
    return el;
  }

  function parse(text) {
    var nodes = {}, order = [], edges = [], opts = {};
    function node(id) {
      if (!nodes[id]) { nodes[id] = { id: id, label: id, desc: "", link: "", kind: "service" }; order.push(id); }
      return nodes[id];
    }
    text.split("\n").forEach(function (raw) {
      var line = raw.trim();
      if (!line || line.charAt(0) === "#") return;
      if (line.charAt(0) === "@") { opts[line.slice(1).split(/\s+/)[0]] = line.slice(1).split(/\s+/).slice(1).join(" ") || true; return; }
      if (line.indexOf("->") !== -1) {
        var label = "", at = line.lastIndexOf(" : ");
        if (at !== -1) { label = line.slice(at + 3).trim(); line = line.slice(0, at); }
        var steps = line.split("->").map(function (s) { return s.split(",").map(function (x) { return x.trim(); }).filter(Boolean); });
        for (var i = 0; i + 1 < steps.length; i++) {
          steps[i].forEach(function (a) { steps[i + 1].forEach(function (b) { node(a); node(b); edges.push({ from: a, to: b, label: label }); }); });
        }
        return;
      }
      var colon = line.indexOf(":");
      if (colon === -1) return;
      var n = node(line.slice(0, colon).trim());
      var parts = line.slice(colon + 1).split("|").map(function (s) { return s.trim(); });
      n.label = parts[0] || n.id;
      n.desc = parts[1] || "";
      n.link = parts[2] || "";
      n.kind = parts[3] || n.kind;
    });
    return { nodes: nodes, order: order, edges: edges, opts: opts };
  }

  // dir "LR": columns of ranks from left to right; "TB": rows of ranks from top to bottom. Positions are worked out
  // on two axes, along the ranks (a) and across them (o), then mapped to x and y.
  function layout(g, font, dir) {
    var nodes = g.nodes, ids = g.order, tb = dir === "TB";
    var RANK_GAP = tb ? 40 : COL_GAP, ITEM_GAP = tb ? 12 : ROW_GAP;
    var rank = {}, out = {}, inn = {};
    ids.forEach(function (id) { out[id] = []; inn[id] = []; });
    g.edges.forEach(function (e) { out[e.from].push(e.to); inn[e.to].push(e.from); });
    var state = {};
    function visit(id) {
      if (state[id] === 2) return rank[id];
      if (state[id] === 1) return -1;
      state[id] = 1;
      var r = 0;
      inn[id].forEach(function (p) { var pr = visit(p); if (pr >= 0) r = Math.max(r, pr + 1); });
      state[id] = 2;
      rank[id] = r;
      return r;
    }
    ids.forEach(visit);
    var cols = [], items = {};
    function place(item) {
      item.along = tb ? item.h : item.w;
      item.across = tb ? item.w : item.h;
      (cols[item.rank] = cols[item.rank] || []).push(item);
      items[item.id] = item;
    }
    ruler.font = font;
    ids.forEach(function (id) {
      var w = Math.max(Math.ceil(ruler.measureText(nodes[id].label).width) + 28, 64);
      place({ id: id, rank: rank[id], w: w, h: NODE_H, node: nodes[id], ups: [], downs: [] });
    });
    // Long edges get a waypoint in every rank they cross.
    var routes = [];
    g.edges.forEach(function (e, n) {
      var a = items[e.from], b = items[e.to];
      if (b.rank <= a.rank) { routes.push({ edge: e, path: [a, b] }); return; }
      var path = [a];
      for (var r = a.rank + 1; r < b.rank; r++) {
        var d = { id: "_" + n + "_" + r, rank: r, w: tb ? DUMMY_H : 0, h: tb ? 0 : DUMMY_H, dummy: true, ups: [], downs: [] };
        place(d);
        path.push(d);
      }
      path.push(b);
      for (var i = 0; i + 1 < path.length; i++) { path[i].downs.push(path[i + 1]); path[i + 1].ups.push(path[i]); }
      routes.push({ edge: e, path: path });
    });
    cols = cols.filter(Boolean);
    cols.forEach(function (col) { col.forEach(function (it, i) { it.pos = i; }); });
    function sweep(list, key) {
      list.forEach(function (col) {
        col.forEach(function (it) {
          var ns = it[key];
          it.bary = ns.length ? ns.reduce(function (s, x) { return s + x.pos; }, 0) / ns.length : it.pos;
        });
        col.sort(function (a, b) { return a.bary - b.bary || a.pos - b.pos; });
        col.forEach(function (it, i) { it.pos = i; });
      });
    }
    for (var s = 0; s < 4; s++) { sweep(cols.slice(1), "ups"); sweep(cols.slice(0, -1).reverse(), "downs"); }
    var spans = cols.map(function (col) {
      return col.reduce(function (sum, it) { return sum + it.across; }, 0) + ITEM_GAP * (col.length - 1);
    });
    var span = Math.max.apply(null, spans), a = PAD;
    cols.forEach(function (col, r) {
      var thick = Math.max.apply(null, col.map(function (it) { return it.along; }).concat([12]));
      var o = PAD + (span - spans[r]) / 2;
      col.forEach(function (it) { it.a = a + (thick - it.along) / 2; it.mid = a + thick / 2; it.o = o; o += it.across + ITEM_GAP; });
      a += thick + RANK_GAP;
    });
    // Pull each item towards its neighbours where there is room.
    for (var pass = 0; pass < 6; pass++) {
      cols.forEach(function (col) {
        col.forEach(function (it, i) {
          var ns = it.ups.concat(it.downs);
          if (!ns.length) return;
          var want = ns.reduce(function (sum, n) { return sum + n.o + n.across / 2; }, 0) / ns.length - it.across / 2;
          var lo = i ? col[i - 1].o + col[i - 1].across + ITEM_GAP : PAD;
          var hi = i + 1 < col.length ? col[i + 1].o - ITEM_GAP - it.across : PAD + span - it.across;
          it.o = Math.max(lo, Math.min(hi, it.o + (want - it.o) * 0.5));
        });
      });
    }
    Object.keys(items).forEach(function (k) {
      var it = items[k];
      it.x = tb ? it.o : it.a;
      it.y = tb ? it.a : it.o;
    });
    var length = a - RANK_GAP + PAD, width = span + 2 * PAD;
    return { items: items, routes: routes, W: tb ? width : length, H: tb ? length : width, out: out, inn: inn, tb: tb };
  }

  // An edge through its waypoints: out of the source's far side, into the target's near side.
  function curve(path, tb) {
    var pts = [];
    path.forEach(function (it, i) {
      if (tb) {
        var x = it.x + it.w / 2;
        if (it.dummy) pts.push([x, it.mid - 6], [x, it.mid + 6]);
        else pts.push(i === 0 ? [x, it.y + it.h] : [x, it.y]);
      } else {
        var y = it.y + it.h / 2;
        if (it.dummy) pts.push([it.mid - 6, y], [it.mid + 6, y]);
        else pts.push(i === 0 ? [it.x + it.w, y] : [it.x, y]);
      }
    });
    var d = "M" + pts[0][0] + "," + pts[0][1];
    for (var i = 1; i < pts.length; i++) {
      var p = pts[i - 1], q = pts[i];
      var m = ((tb ? q[1] - p[1] : q[0] - p[0])) / 2;
      if (Math.abs(m) < 13) { d += " L" + q[0] + "," + q[1]; continue; }
      d += tb ? " C" + p[0] + "," + (p[1] + m) + " " + q[0] + "," + (q[1] - m) + " " + q[0] + "," + q[1]
        : " C" + (p[0] + m) + "," + p[1] + " " + (q[0] - m) + "," + q[1] + " " + q[0] + "," + q[1];
    }
    var k = Math.floor(pts.length / 2);
    var mid = pts.length % 2 ? pts[k] : [(pts[k - 1][0] + pts[k][0]) / 2, (pts[k - 1][1] + pts[k][1]) / 2];
    return { d: d, mid: mid };
  }

  function reach(start, next) {
    var seen = {}, depth = {}, queue = [start];
    depth[start] = 0;
    while (queue.length) {
      var id = queue.shift();
      next[id].forEach(function (n) { if (!(n in depth)) { depth[n] = depth[id] + 1; seen[n] = true; queue.push(n); } });
    }
    return { set: seen, depth: depth };
  }

  // The direction that fits: the source's @direction, else left to right when it fits the column at 85% or
  // more, else top to bottom when that is narrower.
  function choose(g, font, room) {
    if (g.opts.direction === "LR" || g.opts.direction === "TB") return layout(g, font, g.opts.direction);
    var lr = layout(g, font, "LR");
    if (lr.W * 0.85 <= room) return lr;
    var tb = layout(g, font, "TB");
    return tb.W < lr.W ? tb : lr;
  }

  function draw(fig, source) {
    var g = parse(source.textContent);
    var font = "600 13px " + getComputedStyle(fig).getPropertyValue("--font").trim();
    var room = (fig.clientWidth || 640) - 30;
    var L = choose(g, font, room);
    fig.dataset.direction = L.tb ? "TB" : "LR";
    var cascade = Boolean(g.opts.cascade);
    fig.classList.toggle("dg-cascade", cascade);
    var stage = document.createElement("div");
    stage.className = "diagram-stage";
    var root = svg("svg", { viewBox: "0 0 " + L.W + " " + L.H, width: L.W, height: L.H, class: "diagram-svg", role: "group" });
    root.setAttribute("aria-label", fig.getAttribute("aria-label") || "Diagram");
    svg("defs", {}, root).innerHTML = '<marker id="dg-arrow-' + draw.n + '" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9 z" class="dg-arrowhead"/></marker>';
    var edgeLayer = svg("g", { class: "dg-edges" }, root), labelLayer = svg("g", { class: "dg-labels" }, root);
    var nodeLayer = svg("g", { class: "dg-nodes" }, root);
    var edgeEls = L.routes.map(function (rt) {
      var c = curve(rt.path, L.tb);
      var group = svg("g", { class: "dg-edge" }, edgeLayer);
      svg("path", { d: c.d, class: "dg-line", "marker-end": "url(#dg-arrow-" + draw.n + ")" }, group);
      svg("path", { d: c.d, class: "dg-flow" }, group);
      if (rt.edge.label) {
        var t = svg("text", L.tb ? { x: c.mid[0] + 6, y: c.mid[1] + 4, class: "dg-edge-label", "text-anchor": "start" }
          : { x: c.mid[0], y: c.mid[1] - 6, class: "dg-edge-label", "text-anchor": "middle" }, labelLayer);
        t.textContent = rt.edge.label;
        group.label = t;
      }
      group.edge = rt.edge;
      return group;
    });
    var nodeEls = {};
    g.order.forEach(function (id) {
      var it = L.items[id], n = it.node;
      var el = svg("g", { class: "dg-node dg-" + n.kind, tabindex: "0", role: "button", transform: "translate(" + it.x + "," + it.y + ")" }, nodeLayer);
      el.setAttribute("aria-label", n.label + (n.desc ? ". " + n.desc : ""));
      svg("rect", { width: it.w, height: it.h, rx: 7, class: "dg-box" }, el);
      var t = svg("text", { x: it.w / 2, y: it.h / 2 + 4.5, "text-anchor": "middle", class: "dg-text" }, el);
      t.textContent = n.label;
      el.dataset.id = id;
      nodeEls[id] = el;
    });
    stage.appendChild(root);
    var info = document.createElement("div");
    info.className = "diagram-info";
    info.setAttribute("aria-live", "polite");
    var hint = cascade ? "Select a stage to see what reruns when it changes." : "Select a box to follow its connections.";
    info.textContent = hint;
    fig.insertBefore(stage, source);
    fig.insertBefore(info, source);
    fig.classList.add("is-drawn");

    var current = null;
    function select(id) {
      current = id;
      fig.classList.toggle("has-selection", Boolean(id));
      if (!id) {
        g.order.forEach(function (k) { nodeEls[k].classList.remove("is-on", "is-down", "is-up"); nodeEls[k].style.transitionDelay = ""; });
        edgeEls.forEach(function (e) { e.classList.remove("is-on"); });
        info.textContent = hint;
        return;
      }
      var down = reach(id, L.out), up = cascade ? { set: {} } : reach(id, L.inn);
      g.order.forEach(function (k) {
        var el = nodeEls[k];
        el.classList.toggle("is-on", k === id);
        el.classList.toggle("is-down", Boolean(down.set[k]));
        el.classList.toggle("is-up", Boolean(up.set[k]));
        el.style.transitionDelay = down.set[k] ? (down.depth[k] * 90) + "ms" : "";
      });
      edgeEls.forEach(function (e) {
        var a = e.edge.from, b = e.edge.to;
        e.classList.toggle("is-on", (a === id || down.set[a]) && down.set[b] || (!cascade && (b === id || up.set[b]) && up.set[a]));
      });
      var n = g.nodes[id];
      info.textContent = "";
      var strong = document.createElement("strong");
      strong.textContent = n.label;
      info.appendChild(strong);
      if (n.desc) info.appendChild(document.createTextNode(" " + n.desc));
      var names = Object.keys(down.set).map(function (k) { return g.nodes[k].label; });
      if (cascade) {
        info.appendChild(document.createTextNode(names.length ? " Changing it reruns: " + names.join(", ") + "." : " Nothing runs after it."));
      }
      if (n.link) {
        var a = document.createElement("a");
        a.href = n.link;
        a.textContent = "Read more";
        info.appendChild(document.createTextNode(" "));
        info.appendChild(a);
      }
    }
    g.order.forEach(function (id) {
      var el = nodeEls[id];
      el.addEventListener("mouseenter", function () { if (!fig.pinned) select(id); });
      el.addEventListener("focus", function () { select(id); });
      el.addEventListener("click", function () { fig.pinned = fig.pinned === id ? null : id; select(fig.pinned || id); });
      el.addEventListener("keydown", function (ev) {
        if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); var n = g.nodes[id]; if (n.link) location.hash = n.link.replace(/^#/, ""); }
        if (ev.key === "Escape") { fig.pinned = null; el.blur(); select(null); }
      });
    });
    root.addEventListener("mouseleave", function () { if (!fig.pinned) select(null); });
    // Fit: shrink to the column down to 70%, then scroll inside the figure.
    function fit() {
      var room = stage.clientWidth || fig.clientWidth;
      var scale = Math.max(0.7, Math.min(1, room / L.W));
      root.setAttribute("width", Math.round(L.W * scale));
      root.setAttribute("height", Math.round(L.H * scale));
    }
    fit();
    draw.n += 1;
    return { fit: fit, stage: stage, info: info, direction: fig.dataset.direction, room: room };
  }

  function mount(fig, source) {
    var drawn = draw(fig, source);
    if (!window.ResizeObserver) return;
    var last = fig.clientWidth;
    new ResizeObserver(function () {
      var w = fig.clientWidth;
      if (Math.abs(w - last) < 24) { drawn.fit(); return; }
      last = w;
      var g = parse(source.textContent);
      var font = "600 13px " + getComputedStyle(fig).getPropertyValue("--font").trim();
      if ((choose(g, font, w - 30).tb ? "TB" : "LR") === drawn.direction) { drawn.fit(); return; }
      drawn.stage.remove();
      drawn.info.remove();
      fig.classList.remove("has-selection");
      fig.pinned = null;
      drawn = draw(fig, source);
    }).observe(fig);
  }
  draw.n = 0;

  Array.prototype.forEach.call(figures, function (fig) {
    var source = fig.querySelector('script[type="text/x-diagram"]');
    if (!source) return;
    try { mount(fig, source); } catch (err) { if (window.console) console.warn("diagram not drawn", err); }
  });
})();

// A normal link works without scripting. Inline play owns its own window,
// input state and render loop, independent of the homepage scroll animation.
const launchCourse = document.querySelector(".play-launch");
if (launchCourse) launchCourse.addEventListener("click", function (event) {
  if (event.ctrlKey || event.metaKey || event.altKey || event.shiftKey) return;
  event.preventDefault();
  const frame = document.createElement("iframe");
  frame.title = "Balance Robot playground";
  frame.allowFullscreen = true;
  frame.src = launchCourse.href;
  launchCourse.replaceWith(frame);
  frame.scrollIntoView({ block: "center", behavior: "instant" });
  frame.focus({ preventScroll: true });
});
