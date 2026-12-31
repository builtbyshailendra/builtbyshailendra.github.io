// The numbers on the ruler, and things that can be moved around with the mouse.
const ruler = document.querySelector(".ruler");
const measure = () => {
  const half = ruler.offsetWidth / 2, step = 120, marks = [];
  for (let i = -Math.floor(half / step); i * step <= half; i++) {
    const mark = document.createElement("span");
    mark.style.left = `${half + i * step}px`;
    mark.textContent = Math.abs(i) * 5;
    marks.push(mark);
  }
  ruler.replaceChildren(...marks);
};
measure();
addEventListener("resize", measure);

let above = 1;
const reset = document.getElementById("reset");
const restore = [];
function clearDesk() {
  for (const undo of restore) undo();
  above = 1;
  reset.hidden = true;
}
reset.onclick = clearDesk;
addEventListener("keydown", e => { if (e.key === "Escape") clearDesk(); });
addEventListener("resize", clearDesk);
for (const thing of document.querySelectorAll(".object")) {
  let x = 0, y = 0, from = null;
  restore.push(() => {
    from = null;
    x = y = 0;
    thing.style.removeProperty("translate");
    thing.style.removeProperty("z-index");
    thing.classList.remove("held");
  });
  thing.addEventListener("pointerdown", (e) => {
    if (e.pointerType !== "mouse" || e.button !== 0) return;
    e.preventDefault();
    from = [e.clientX - x, e.clientY - y];
    thing.setPointerCapture(e.pointerId);
    thing.style.zIndex = ++above;
    thing.classList.add("held");
  });
  thing.addEventListener("pointermove", (e) => {
    if (!from) return;
    const box = thing.getBoundingClientRect();
    const left = box.left - x;
    // Leave room for the paper tabs that extend beyond the rotated sheet.
    const room = document.documentElement.clientWidth - box.width;
    const gutter = Math.max(0, Math.min(32, room / 2));
    x = Math.max(gutter - left, Math.min(e.clientX - from[0], room - left - gutter));
    y = e.clientY - from[1];
    thing.style.translate = `${x}px ${y}px`;
    reset.hidden = false;
  });
  for (const end of ["pointerup", "pointercancel", "lostpointercapture"]) thing.addEventListener(end, () => {
    from = null;
    thing.classList.remove("held");
  });
}
