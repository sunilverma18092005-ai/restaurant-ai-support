// Shared UI behaviors: loader, particles, cursor glow, counters, nav, favorites, and order tracking.
const $ = (selector, scope = document) => scope.querySelector(selector);
const $$ = (selector, scope = document) => [...scope.querySelectorAll(selector)];

window.addEventListener("load", () => {
  $("#loader")?.classList.add("hidden");
  if (window.AOS) AOS.init({ once: true, duration: 750, offset: 80 });
});

document.addEventListener("DOMContentLoaded", () => {
  $("#navToggle")?.addEventListener("click", () => $("#mobileMenu")?.classList.toggle("hidden"));
  markActiveNav();
  setupCursorGlow();
  setupParticles();
  setupCounters();
  setupFavorites();
  setupOrderTracking();
  setupCartButtons();
});

function markActiveNav() {
  const path = window.location.pathname;
  $$(".nav-link").forEach((link) => {
    if (link.getAttribute("href") === path) link.classList.add("active");
  });
}

function setupCursorGlow() {
  const glow = $("#cursorGlow");
  if (!glow) return;
  window.addEventListener("mousemove", (event) => {
    glow.style.left = `${event.clientX}px`;
    glow.style.top = `${event.clientY}px`;
  });
}

function setupParticles() {
  const canvas = $("#particles");
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  let particles = [];
  const resize = () => {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
    particles = Array.from({ length: Math.min(110, Math.floor(window.innerWidth / 12)) }, () => ({
      x: Math.random() * canvas.width,
      y: Math.random() * canvas.height,
      r: Math.random() * 1.8 + 0.4,
      vx: (Math.random() - 0.5) * 0.25,
      vy: (Math.random() - 0.5) * 0.25,
    }));
  };
  const draw = () => {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = "rgba(248,250,252,.55)";
    particles.forEach((p) => {
      p.x += p.vx;
      p.y += p.vy;
      if (p.x < 0 || p.x > canvas.width) p.vx *= -1;
      if (p.y < 0 || p.y > canvas.height) p.vy *= -1;
      ctx.beginPath();
      ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
      ctx.fill();
    });
    requestAnimationFrame(draw);
  };
  resize();
  draw();
  window.addEventListener("resize", resize);
}

function setupCounters() {
  const counters = $$("[data-counter]");
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      const el = entry.target;
      const target = Number(el.dataset.counter);
      let value = 0;
      const step = Math.max(1, Math.ceil(target / 45));
      const tick = () => {
        value += step;
        el.textContent = value >= target ? target : value;
        if (value < target) requestAnimationFrame(tick);
      };
      tick();
      observer.unobserve(el);
    });
  });
  counters.forEach((counter) => observer.observe(counter));
}

function setupFavorites() {
  $$(".favorite-btn").forEach((button) => {
    button.addEventListener("click", () => {
      button.classList.toggle("active");
      const icon = $("i", button);
      if (icon) icon.className = button.classList.contains("active") ? "bi bi-heart-fill" : "bi bi-heart";
    });
  });
}

function setupCartButtons() {
  $$(".add-cart").forEach((button) => {
    button.addEventListener("click", () => {
      button.classList.add("added");
      button.textContent = "Added";
      setTimeout(() => {
        button.classList.remove("added");
        button.textContent = "Add to cart";
      }, 1400);
    });
  });
}

function setupOrderTracking() {
  const form = $("#orderTrackForm");
  if (!form) return;
  const input = $("#orderCode");
  const result = $("#orderResult");
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    result.innerHTML = "<div class='skeleton'>Checking order status...</div>";
    try {
      const response = await fetch(`/api/order/${encodeURIComponent(input.value.trim())}`);
      const data = await response.json();
      if (!response.ok) {
        result.innerHTML = `<span class="text-pink-300">${data.error}</span>`;
        return;
      }
      result.innerHTML = `<div class="grid gap-2"><strong>${data.tracking_code} · ${data.status}</strong><span>${data.items}</span><span class="text-amber-300">ETA: ${data.eta}</span><span>Total: Rs. ${Number(data.total).toFixed(0)}</span></div>`;
    } catch (error) {
      result.innerHTML = "<span class='text-pink-300'>Order tracking is unavailable right now.</span>";
    }
  });
}
