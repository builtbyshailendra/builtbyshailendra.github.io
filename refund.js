// Snapshot of the five Field Copilot drills linked beside the results.
(() => {
  const fault = document.getElementById("fault");
  const outcome = document.getElementById("outcome");
  const blind = document.getElementById("blind");
  const notes = [
    outcome.textContent,
    "The provider never saw the first call. The key was still valid, so the worker could safely retry with the same key.",
    "The provider had already paid. Its receipt confirmed the refund. A blind retry also paid once because the key was still valid.",
    "The worker lost the reply before it saved the result. The receipt recovered the outcome without a second call.",
    "The provider paid once, but the worker could not verify that. The worker held the request for review. The blind retry relied on a still-valid key.",
  ];
  function show() {
    const duplicate = fault.selectedIndex === 0;
    blind.textContent = duplicate ? "2 refunds" : "1 refund";
    blind.classList.toggle("double", duplicate);
    outcome.textContent = notes[fault.selectedIndex];
  }
  fault.hidden = false;
  fault.labels[0].hidden = false;
  fault.addEventListener("change", show);
  show();
})();
