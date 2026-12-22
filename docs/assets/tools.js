/* Face Liveness Playbook: chart tooltips and three small calculators.
 * No dependencies and no network requests. Every tool shows usable values without JavaScript. */
(function () {
  "use strict";

  /* ---------------------------------------------------------------- maths */

  // Normal distribution function (Abramowitz and Stegun 7.1.26, error below 1.5e-7).
  function phi(x) {
    var t = 1 / (1 + 0.3275911 * Math.abs(x) / Math.SQRT2);
    var tail = t * (0.254829592 + t * (-0.284496736 + t * (1.421413741 + t * (-1.453152027 + t * 1.061405429))));
    var erf = 1 - tail * Math.exp(-x * x / 2);
    return x >= 0 ? (1 + erf) / 2 : (1 - erf) / 2;
  }
  function logit(p) { return Math.log(p / (1 - p)); }

  // Exact one-sided 95% upper limit for `errors` in `n` trials (Clopper-Pearson).
  function upperLimit(errors, n) {
    if (errors >= n) return 1;
    var lo = errors / n, hi = 1;
    for (var i = 0; i < 60; i++) {
      var p = (lo + hi) / 2, term = n * Math.log(1 - p), sum = Math.exp(term);
      for (var k = 1; k <= errors; k++) {
        term += Math.log((n - k + 1) / k) + Math.log(p / (1 - p));
        sum += Math.exp(term);
      }
      if (sum > 0.05) lo = p; else hi = p;
    }
    return (lo + hi) / 2;
  }

  /* ---------------------------------------------------------------- formatting */

  function percent(x) {
    var v = 100 * x;
    return (v > 0 && v < 0.05 ? "<0.1" : v.toFixed(v >= 99.95 || v === 0 ? 0 : 1)) + "%";
  }
  function count(x) { return Math.round(x).toLocaleString("en-US"); }
  function set(root, name, text) {
    var node = root.querySelector('[data-out="' + name + '"]');
    if (node) node.textContent = text;
  }
  function number(root, name) {
    var field = root.querySelector('[name="' + name + '"]');
    var v = parseFloat(field.value);
    if (!isFinite(v)) v = 0;
    if (field.min !== "") v = Math.max(v, parseFloat(field.min));
    if (field.max !== "") v = Math.min(v, parseFloat(field.max));
    return v;
  }

  /* ---------------------------------------------------------------- threshold explorer */

  // Same simulation as tools/draw_charts.py: score = 100 * sigmoid(z), z ~ Normal(mean, sd).
  var LIVE = [1.9, 0.9];
  var ATTACKS = { print: [-2.4, 0.9], replay: [-1.4, 1.0], mask: [-0.7, 1.0] };
  var AXIS = { left: 16, right: 624, top: 26, base: 214 };

  function below(score, d) { return phi((logit(score / 100) - d[0]) / d[1]); }
  function density(score, d) {
    var p = score / 100, z = (logit(p) - d[0]) / d[1];
    return Math.exp(-z * z / 2) / Math.sqrt(2 * Math.PI) / d[1] / (p * (1 - p));
  }

  function explorer(root) {
    var svg = root.querySelector("svg"), points = [], peak = 0, s;
    for (s = 0.5; s < 99.6; s += 0.75) points.push(s);
    points.forEach(function (p) {
      peak = Math.max(peak, density(p, LIVE));
      if (p > 2) Object.keys(ATTACKS).forEach(function (k) { peak = Math.max(peak, density(p, ATTACKS[k])); });
    });
    function x(v) { return AXIS.left + (AXIS.right - AXIS.left) * v / 100; }
    function y(v) { return AXIS.base - (AXIS.base - AXIS.top) * Math.min(v / peak, 1); }
    function part(name) { return svg.querySelector('[data-part="' + name + '"]'); }
    function curve(d, keep, closed) {
      var list = points.filter(keep);
      if (!list.length) return "";
      var path = "M" + list.map(function (v) { return x(v).toFixed(1) + " " + y(density(v, d)).toFixed(1); }).join("L");
      return closed ? path + "L" + x(list[list.length - 1]).toFixed(1) + " " + AXIS.base + "L" + x(list[0]).toFixed(1) + " " + AXIS.base + "Z" : path;
    }
    function all() { return true; }
    function update() {
      var t = number(root, "threshold"), attack = ATTACKS[root.querySelector("select").value];
      var refused = below(t, LIVE), accepted = 1 - below(t, attack), right = t > 78;
      part("live-line").setAttribute("d", curve(LIVE, all));
      part("spoof-line").setAttribute("d", curve(attack, all));
      part("live-tail").setAttribute("d", curve(LIVE, function (v) { return v <= t; }, true));
      part("spoof-tail").setAttribute("d", curve(attack, function (v) { return v >= t; }, true));
      part("threshold").setAttribute("x1", x(t));
      part("threshold").setAttribute("x2", x(t));
      part("threshold-label").setAttribute("x", x(t) + (right ? -6 : 6));
      part("threshold-label").setAttribute("text-anchor", right ? "end" : "start");
      part("threshold-label").textContent = "Threshold " + t;
      set(root, "threshold", t);
      set(root, "apcer", percent(accepted));
      set(root, "apcer-count", count(accepted * 1000) + " of 1,000 attacks get through");
      set(root, "bpcer", percent(refused));
      set(root, "bpcer-count", count(refused * 1000) + " of 1,000 genuine people are refused");
    }
    root.addEventListener("input", update);
    update();
  }

  /* ---------------------------------------------------------------- how sure is a test result */

  function certainty(root) {
    function update() {
      var n = Math.max(1, Math.round(number(root, "tested"))), k = Math.min(n, Math.round(number(root, "accepted")));
      var high = upperLimit(k, n);
      set(root, "measured", percent(k / n));
      set(root, "limit", percent(high));
      set(root, "sentence", "The test measured " + percent(k / n) + ". With 95% confidence, the true rate is at most " + percent(high) + ".");
    }
    root.addEventListener("input", update);
    update();
  }

  /* ---------------------------------------------------------------- monthly impact */

  function impact(root) {
    function update() {
      var sessions = number(root, "sessions"), attacks = sessions * number(root, "share") / 100;
      var genuine = sessions - attacks, passed = attacks * number(root, "apcer") / 100;
      var refused = genuine * number(root, "bpcer") / 100, stopped = attacks - passed;
      var total = refused + stopped, share = total > 0 ? refused / total : 0;
      set(root, "attacks", count(attacks));
      set(root, "passed", count(passed));
      set(root, "stopped", count(stopped));
      set(root, "refused", count(refused));
      set(root, "share", percent(share));
      set(root, "loss", count(passed * number(root, "loss")));
      set(root, "support", count(refused * number(root, "cost")));
      set(root, "total", count(passed * number(root, "loss") + refused * number(root, "cost")));
    }
    root.addEventListener("input", update);
    update();
  }

  /* ---------------------------------------------------------------- chart tooltips */

  function tooltips() {
    var tip = document.createElement("div");
    tip.className = "pb-tip";
    tip.hidden = true;
    document.body.appendChild(tip);
    document.addEventListener("pointermove", function (event) {
      var mark = event.target.closest ? event.target.closest(".pb-svg [data-tip]") : null;
      if (!mark) { tip.hidden = true; return; }
      tip.textContent = mark.getAttribute("data-tip");
      tip.hidden = false;
      var box = tip.getBoundingClientRect();
      tip.style.left = Math.max(8, Math.min(event.clientX - box.width / 2, window.innerWidth - box.width - 8)) + "px";
      tip.style.top = (event.clientY > box.height + 20 ? event.clientY - box.height - 14 : event.clientY + 18) + "px";
    }, { passive: true });
    document.addEventListener("scroll", function () { tip.hidden = true; }, { passive: true });
  }

  function start() {
    var tools = { threshold: explorer, certainty: certainty, impact: impact };
    document.querySelectorAll("[data-tool]").forEach(function (root) { tools[root.getAttribute("data-tool")](root); });
    if (document.querySelector(".pb-svg [data-tip]")) tooltips();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
