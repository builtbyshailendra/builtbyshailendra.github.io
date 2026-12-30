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
for (const thing of document.querySelectorAll(".object")) {
  let x = 0, y = 0, from = null;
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
    [x, y] = [e.clientX - from[0], e.clientY - from[1]];
    thing.style.translate = `${x}px ${y}px`;
  });
  for (const end of ["pointerup", "pointercancel"]) thing.addEventListener(end, () => {
    from = null;
    thing.classList.remove("held");
  });
}
