// The page works without this. It offers the right file, and shows one picture at a time.
const ua = navigator.userAgent, phone = /Android|iPhone|iPad|Mobile/.test(ua) || (/Mac/.test(ua) && navigator.maxTouchPoints > 1);
const system = phone ? null : /Windows/.test(ua) ? "windows" : /Mac/.test(ua) ? "mac" : /Linux/.test(ua) ? "linux" : null;
if (system) {
  const row = document.getElementById(system), get = document.getElementById("get"), name = row.querySelector("h3").textContent;
  row.classList.add("yours");
  row.parentElement.prepend(row);
  get.textContent = `Download for ${name}`;
  // Linux needs a choice of package first.
  if (system !== "linux") { get.href = row.querySelector(".button").href; document.getElementById("other").hidden = false; }
}

const frames = document.getElementById("frames"), bar = document.getElementById("tabs"), all = [...frames.children];
const show = (n, focus) => all.forEach((f, i) => {
  const b = bar.children[i], on = i === n;
  f.hidden = !on; b.setAttribute("aria-selected", on); b.tabIndex = on ? 0 : -1;
  if (on && focus) b.focus();
});
bar.setAttribute("role", "tablist"); bar.setAttribute("aria-label", "Parts of the app");
all.forEach((f, i) => {
  const b = document.createElement("button");
  b.type = "button"; b.id = `tab-${i}`; b.textContent = f.dataset.tab;
  b.setAttribute("role", "tab"); b.setAttribute("aria-controls", (f.id = `view-${i}`));
  f.setAttribute("role", "tabpanel"); f.setAttribute("aria-labelledby", b.id);
  b.onclick = () => show(i);
  b.onkeydown = (e) => { const to = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: all.length - 1 }[e.key]; if (to !== undefined) { e.preventDefault(); show((to + all.length) % all.length, true); } };
  bar.append(b);
});
frames.classList.add("on"); bar.hidden = false; show(0);
