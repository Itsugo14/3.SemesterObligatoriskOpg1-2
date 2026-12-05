const apiUrl = "/api/trophies";
const elements = {
  list: document.querySelector("#trophy-list"),
  count: document.querySelector("#result-count"),
  empty: document.querySelector("#empty-state"),
  search: document.querySelector("#search-input"),
  year: document.querySelector("#year-filter"),
  sort: document.querySelector("#sort-select"),
  dialog: document.querySelector("#trophy-dialog"),
  form: document.querySelector("#trophy-form"),
  competition: document.querySelector("#competition-input"),
  trophyYear: document.querySelector("#trophy-year-input"),
  formError: document.querySelector("#form-error"),
  dialogTitle: document.querySelector("#dialog-title"),
  dialogEyebrow: document.querySelector("#dialog-eyebrow"),
  saveButton: document.querySelector("#save-button"),
  toast: document.querySelector("#toast"),
};

let trophies = [];
let editingId = null;
let toastTimeout;

async function request(url, options) {
  const response = await fetch(url, {
    ...options,
    headers: {
      ...(options?.body ? { "Content-Type": "application/json" } : {}),
      ...options?.headers,
    },
  });
  const payload = await response.json();
  if (!response.ok) {
    throw new Error(payload.error || "Something went wrong.");
  }
  return payload;
}

function showToast(message, isError = false) {
  elements.toast.textContent = message;
  elements.toast.classList.toggle("error", isError);
  elements.toast.classList.add("visible");
  clearTimeout(toastTimeout);
  toastTimeout = setTimeout(() => elements.toast.classList.remove("visible"), 3200);
}

function filteredTrophies() {
  const search = elements.search.value.trim().toLocaleLowerCase();
  return trophies.filter((trophy) =>
    trophy.competition.toLocaleLowerCase().includes(search),
  );
}

function render() {
  const visibleTrophies = filteredTrophies();
  elements.count.textContent = visibleTrophies.length;
  elements.list.replaceChildren();
  elements.empty.hidden = visibleTrophies.length > 0;

  for (const trophy of visibleTrophies) {
    const row = document.createElement("tr");
    const number = document.createElement("td");
    number.className = "number-column";
    number.textContent = String(trophy.id).padStart(2, "0");

    const competitionCell = document.createElement("td");
    const competition = document.createElement("div");
    competition.className = "competition-cell";
    const icon = document.createElement("span");
    icon.className = "trophy-icon";
    icon.setAttribute("aria-hidden", "true");
    icon.textContent = "✦";
    const name = document.createElement("span");
    name.textContent = trophy.competition;
    competition.append(icon, name);
    competitionCell.append(competition);

    const yearCell = document.createElement("td");
    const year = document.createElement("span");
    year.className = "year-tag";
    year.textContent = trophy.year;
    yearCell.append(year);

    const actions = document.createElement("td");
    const actionGroup = document.createElement("div");
    actionGroup.className = "row-actions";
    actionGroup.append(
      makeActionButton("Edit", "✎", trophy.id, "edit"),
      makeActionButton("Delete", "×", trophy.id, "delete", "delete"),
    );
    actions.append(actionGroup);

    row.append(number, competitionCell, yearCell, actions);
    elements.list.append(row);
  }
}

function makeActionButton(label, symbol, id, action, extraClass = "") {
  const button = document.createElement("button");
  button.type = "button";
  button.className = `icon-button ${extraClass}`.trim();
  button.dataset.action = action;
  button.dataset.id = id;
  button.setAttribute("aria-label", `${label} ${trophies.find((item) => item.id === id).competition}`);
  button.textContent = symbol;
  return button;
}

async function loadTrophies() {
  const params = new URLSearchParams();
  if (elements.year.value) params.set("year", elements.year.value);
  if (elements.sort.value !== "added") params.set("sort", elements.sort.value);

  try {
    trophies = await request(`${apiUrl}?${params}`);
    render();
  } catch (error) {
    showToast(error.message, true);
  }
}

function openDialog(trophy = null) {
  editingId = trophy?.id ?? null;
  elements.form.reset();
  elements.formError.hidden = true;
  elements.formError.textContent = "";
  elements.dialogTitle.textContent = trophy ? "Update this win" : "A new achievement";
  elements.dialogEyebrow.textContent = trophy ? "EDIT THE ARCHIVE" : "ADD TO THE ARCHIVE";
  elements.saveButton.textContent = trophy ? "Save changes" : "Save trophy";
  elements.competition.value = trophy?.competition ?? "";
  elements.trophyYear.value = trophy?.year ?? "";
  elements.dialog.showModal();
  elements.competition.focus();
}

document.querySelector("#add-button").addEventListener("click", () => openDialog());
document.querySelector("#empty-add-button").addEventListener("click", () => openDialog());
document.querySelector("#close-dialog").addEventListener("click", () => elements.dialog.close());
document.querySelector("#cancel-dialog").addEventListener("click", () => elements.dialog.close());
document.querySelector("#clear-filters").addEventListener("click", () => {
  elements.search.value = "";
  elements.year.value = "";
  elements.sort.value = "added";
  loadTrophies();
});
elements.search.addEventListener("input", render);
elements.year.addEventListener("change", loadTrophies);
elements.sort.addEventListener("change", loadTrophies);

elements.form.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (!elements.form.reportValidity()) return;

  const payload = {
    competition: elements.competition.value.trim(),
    year: Number(elements.trophyYear.value),
  };
  const url = editingId === null ? apiUrl : `${apiUrl}/${editingId}`;
  const method = editingId === null ? "POST" : "PUT";

  elements.saveButton.disabled = true;
  elements.formError.hidden = true;
  try {
    await request(url, { method, body: JSON.stringify(payload) });
    elements.dialog.close();
    showToast(editingId === null ? "Trophy added to the shelf." : "Trophy details updated.");
    await loadTrophies();
  } catch (error) {
    elements.formError.textContent = error.message;
    elements.formError.hidden = false;
  } finally {
    elements.saveButton.disabled = false;
  }
});

elements.list.addEventListener("click", async (event) => {
  const button = event.target.closest("button[data-action]");
  if (!button) return;
  const trophy = trophies.find((item) => item.id === Number(button.dataset.id));
  if (!trophy) return;

  if (button.dataset.action === "edit") {
    openDialog(trophy);
    return;
  }

  if (!window.confirm(`Remove "${trophy.competition}" from the collection?`)) return;
  try {
    await request(`${apiUrl}/${trophy.id}`, { method: "DELETE" });
    showToast("Trophy removed from the shelf.");
    await loadTrophies();
  } catch (error) {
    showToast(error.message, true);
  }
});

loadTrophies();
