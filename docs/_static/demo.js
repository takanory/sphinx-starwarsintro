// Add a button to each demo that plays its crawls from the beginning.
document.addEventListener("DOMContentLoaded", () => {
  for (const demo of document.querySelectorAll(".demo")) {
    const button = document.createElement("button");
    button.type = "button";
    const show = (playing) => {
      // Removing the animations for a moment makes them start again.
      demo.classList.add("restarting");
      demo.classList.toggle("playing", playing);
      void demo.offsetWidth;
      demo.classList.remove("restarting");
      button.textContent = playing ? "■ Stop" : "▶ Play";
    };
    button.addEventListener("click", () => {
      show(!demo.classList.contains("playing"));
    });
    demo.append(button);
    show(false);
  }
});
