const errorBox = document.getElementById("error");
const countEl = document.getElementById("available-count");

function render(card, available) {
  card.classList.toggle("available", available);
  card.classList.toggle("unavailable", !available);
  card.querySelector(".status").textContent = available ? "Available" : "Unavailable";
  card.querySelector(".toggle").checked = available;
}

document.querySelectorAll(".user-card").forEach((card) => {
  const toggle = card.querySelector(".toggle");

  toggle.addEventListener("change", async () => {
    const wanted = toggle.checked;
    errorBox.hidden = true;
    toggle.disabled = true;
    render(card, wanted); // optimistic update

    try {
      const res = await fetch(`/api/users/${card.dataset.id}/availability`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ available: wanted }),
      });
      if (!res.ok) throw new Error((await res.json()).error || "Request failed");
      const data = await res.json();
      render(card, data.available); // sync with what the database confirmed
      countEl.textContent = data.available_count;
    } catch (err) {
      render(card, !wanted); // roll back on failure
      errorBox.textContent = `Could not update: ${err.message}`;
      errorBox.hidden = false;
    } finally {
      toggle.disabled = false;
    }
  });
});
