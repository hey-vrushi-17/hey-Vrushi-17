// Role cycling in hero
const roles = [
  "Full-Stack Developer",
  "Flutter & Mobile Builder",
  "Backend & RTC Engineer",
  "Cloud & UI Crafter",
];
let roleIdx = 0;
const roleEl = document.getElementById("cycling-role");
if (roleEl) {
  setInterval(() => {
    roleIdx = (roleIdx + 1) % roles.length;
    roleEl.textContent = roles[roleIdx];
  }, 2600);
}

// Theme toggle
const root = document.documentElement;
const themeBtn = document.getElementById("theme-toggle");
const themeIcon = document.getElementById("theme-icon");
const saved = localStorage.getItem("vrushi-theme");
if (saved) {
  root.setAttribute("data-theme", saved);
  themeIcon.textContent = saved === "light" ? "☾" : "☀";
}
themeBtn?.addEventListener("click", () => {
  const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
  root.setAttribute("data-theme", next);
  localStorage.setItem("vrushi-theme", next);
  themeIcon.textContent = next === "light" ? "☾" : "☀";
});

// 3D tilt & radial spotlight on cards
document.querySelectorAll(".tilt-card").forEach((card) => {
  card.addEventListener("mousemove", (e) => {
    const rect = card.getBoundingClientRect();
    const x = e.clientX - rect.left;
    const y = e.clientY - rect.top;
    const rx = ((y / rect.height) - 0.5) * -8;
    const ry = ((x / rect.width) - 0.5) * 8;
    card.style.setProperty("--mx", `${x}px`);
    card.style.setProperty("--my", `${y}px`);
    card.style.transform = `perspective(900px) rotateX(${rx}deg) rotateY(${ry}deg)`;
  });
  card.addEventListener("mouseleave", () => {
    card.style.transform = "perspective(900px) rotateX(0deg) rotateY(0deg)";
  });
});

// Stack filter tabs
const tabs = document.querySelectorAll(".tab");
const chips = document.querySelectorAll("#stack-grid .chip");
tabs.forEach((tab) => {
  tab.addEventListener("click", () => {
    tabs.forEach((t) => t.classList.remove("active"));
    tab.classList.add("active");
    const filter = tab.dataset.filter;
    chips.forEach((chip) => {
      chip.classList.toggle("hidden", filter !== "all" && chip.dataset.cat !== filter);
    });
  });
});

// Scroll reveal
const io = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("visible");
        io.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.12 }
);
document.querySelectorAll(".reveal").forEach((el) => io.observe(el));
