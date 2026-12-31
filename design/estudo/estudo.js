// Bar to compare the directions on the real site.
(() => {
  const bar = document.createElement("div"), set = (k, v) => { document.documentElement.dataset[k] = v }, LOOKS = ["Hoje", "1. Vidro", "2. Palco", "3. Gravura"], buttons = []; bar.id = "looks"; bar.setAttribute("role", "group"); bar.setAttribute("aria-label", "Opções do estudo");
  const add = (text, on, act) => { const b = document.createElement("button"); b.type = "button"; b.textContent = text; b.onclick = () => { act(); show() }; buttons.push([b, on]); bar.append(b) }, show = () => buttons.forEach(([b, on]) => b.setAttribute("aria-pressed", on()));
  const look = n => { set("look", n); try { sessionStorage.setItem("look", n) } catch {} dispatchEvent(new Event("resize")); if (D) { aim(); render(); wake() } }, day = v => { $("theme").value = v; $("theme").onchange({target: $("theme")}) };
  LOOKS.forEach((t, i) => add(t, () => document.documentElement.dataset.look === String(i), () => look(String(i)))); bar.append(document.createElement("i"));
  add("Noite", () => root.dataset.theme === "dark", () => day("dark")); add("Atlas", () => root.dataset.theme === "light", () => day("light")); document.body.append(bar); show(); $("theme").addEventListener("change", () => setTimeout(show));
})();
