const statusOptions = ["scheduled", "completed", "cancelled", "no show"];
const days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"];

const pages = {
  appointments: {
    title: "Appointments", item: "appointment", route: "appointment", create: "Create", icon: "▦",
    description: "Book visits and track their status.",
    fields: [["patient_id", "Patient", "@patients"], ["doctor_id", "Doctor", "@doctors"],
      ["appointment_date", "Date", "date"], ["appointment_time", "Time", "time"],
      ["status", "Status", statusOptions], ["reason", "Reason for visit", "textarea", true]],
    columns: ["patient_id", "doctor_id", "appointment_date", "appointment_time", "status"],
  },
  patients: {
    title: "Patients", item: "patient", route: "patients", create: "register", icon: "♙",
    description: "Register patients and manage their contact details.",
    fields: [["name", "Full name"], ["email", "Email", "email"], ["phone", "Phone", "tel"],
      ["dob", "Date of birth", "date"], ["gender", "Gender", ["Male", "Female", "Other"]],
      ["address", "Address", "textarea", true]],
    columns: ["name", "email", "phone", "dob", "gender"],
  },
  doctors: {
    title: "Doctors", item: "doctor", route: "doctors", create: "Add", icon: "✚",
    description: "Manage the clinic’s doctors, specialties, and departments.",
    fields: [["name", "Full name"], ["email", "Email", "email"], ["phone", "Phone", "tel"],
      ["specialization", "Specialization"], ["department_id", "Department", "@departments"],
      ["experience_years", "Years of experience", "number"]],
    columns: ["name", "specialization", "department_id", "email", "phone"],
  },
  departments: {
    title: "Departments", item: "department", route: "departments", create: "Create", icon: "▤",
    description: "Manage the departments in your clinic.",
    fields: [["name", "Name"], ["description", "Description", "textarea"]],
    columns: ["name", "description"],
  },
  schedules: {
    title: "Doctor schedules", item: "schedule", route: "doctor_schedule", create: "Add", icon: "◷",
    description: "Set and review doctors’ weekly working hours.",
    fields: [["doctor_id", "Doctor", "@doctors"], ["day_of_week", "Day", days],
      ["start_time", "Starts at", "time"], ["end_time", "Ends at", "time"]],
    columns: ["doctor_id", "day_of_week", "start_time", "end_time"],
  },
  prescriptions: {
    title: "Prescriptions", item: "prescription", route: "prescription", create: "Add", icon: "℞",
    description: "Record prescriptions for patient appointments.",
    fields: [["appointment_id", "Appointment", "@appointments"], ["medicines", "Medicines", "textarea"],
      ["dosage_notes", "Dosage notes", "textarea", true]],
    columns: ["appointment_id", "medicines", "dosage_notes", "issued_on"],
  },
};

const $ = (selector) => document.querySelector(selector);
const search = $("#search");
const add = $("#add");
const editor = $("#editor");
const form = $("#record-form");
const save = $("#save");
const notice = $("#notice");
const results = $("#results");
const summary = $("#summary");
let view;
let editing;
let saving = false;

function element(tag, content = "", className = "") {
  const node = document.createElement(tag);
  node.textContent = content;
  node.className = className;
  return node;
}

function action(label, handler, className) {
  const button = element("button", label, className);
  button.type = "button";
  button.addEventListener("click", handler);
  return button;
}

async function request(page, suffix = "", method = "GET", data) {
  const options = { method };
  if (data) {
    options.headers = { "Content-Type": "application/json" };
    options.body = JSON.stringify(data);
  }
  const response = await fetch(`/api/${page.route}/${suffix}`, options);
  if (response.ok) return response.json();
  const { detail } = await response.json().catch(() => ({}));
  const message = Array.isArray(detail)
    ? detail.map(({ loc, msg }) => `${loc.at(-1)} — ${msg}`).join(" · ")
    : detail;
  throw new Error(message || `Request failed (HTTP ${response.status}).`);
}

function relatedLabel(key, record) {
  if (key === "appointments") {
    return `#${record.id} · ${record.appointment_date} ${record.appointment_time.slice(0, 5)}`;
  }
  return record.name;
}

function display(record, field, current) {
  const value = record[field];
  const type = current.page.fields.find(([name]) => name === field)?.[2];
  if (typeof type === "string" && type.startsWith("@")) {
    const key = type.slice(1);
    const related = current.lookups[key].find(({ id }) => id === value);
    return related ? relatedLabel(key, related) : `#${value}`;
  }
  if (value == null || value === "") return "—";
  if (type === "time") return value.slice(0, 5);
  if (type === "date" || field === "issued_on") {
    const date = new Date(`${value}T00:00:00`);
    return new Intl.DateTimeFormat(undefined, { dateStyle: "medium" }).format(date);
  }
  return String(value);
}

for (const [key, page] of Object.entries(pages)) {
  const link = element("a");
  link.href = `#${key}`;
  const icon = element("span", page.icon, "nav-icon");
  icon.setAttribute("aria-hidden", "true");
  link.append(icon, page.title);
  $("#navigation").append(link);
}

async function load() {
  const hash = location.hash.slice(1);
  const key = Object.hasOwn(pages, hash) ? hash : "appointments";
  const page = pages[key];
  const current = { key, page, rows: [], lookups: {}, ready: false };
  view = current;
  $("#title").textContent = page.title;
  $("#description").textContent = page.description;
  $("#list-title").textContent = `All ${page.title.toLowerCase()}`;
  $("#count").textContent = "";
  add.textContent = key === "appointments" ? "+ Book appointment" : `+ Add ${page.item}`;
  add.disabled = search.disabled = true;
  search.value = "";
  summary.hidden = true;
  results.replaceChildren();
  notice.textContent = "Loading records…";
  for (const link of $("#navigation").children) {
    if (link.hash === `#${key}`) link.setAttribute("aria-current", "page");
    else link.removeAttribute("aria-current");
  }
  const related = [...new Set(page.fields.map(([, , type]) => type)
    .filter((type) => typeof type === "string" && type.startsWith("@"))
    .map((type) => type.slice(1)))];
  try {
    const [rows, ...lists] = await Promise.all([request(page), ...related.map((name) => request(pages[name]))]);
    if (current !== view) return;
    current.rows = rows.sort((a, b) => b.id - a.id);
    current.lookups = Object.fromEntries(related.map((name, index) => [name, lists[index]]));
    current.ready = true;
    add.disabled = search.disabled = false;
    if (key === "appointments") {
      const totals = [["Total visits", rows.length], ...statusOptions.map((status) =>
        [status, rows.filter((record) => record.status === status).length])];
      summary.replaceChildren(...totals.map(([label, total]) => {
        const card = element("div", "", "metric");
        card.append(element("span", label), element("strong", total));
        return card;
      }));
      summary.hidden = false;
    }
    render();
  } catch (error) {
    if (current !== view) return;
    notice.textContent = `Could not load records. ${error.message} `;
    notice.append(action("Retry", load));
  }
}

function render() {
  if (!view.ready) return;
  const current = view;
  const { page, rows } = current;
  const query = search.value.trim().toLowerCase();
  const visible = rows.filter((record) => [record.id, ...page.columns.map((field) =>
    display(record, field, current))].some((value) => String(value).toLowerCase().includes(query)));
  $("#count").textContent = `${visible.length} of ${rows.length} records`;
  notice.textContent = "";
  if (!visible.length) {
    const empty = element("div", "", "empty");
    empty.append(element("strong", query ? "No matching records" : `No ${page.title.toLowerCase()} yet`),
      element("p", query ? "Try a different search." : `Use the button above to add a ${page.item}.`));
    results.replaceChildren(empty);
    return;
  }
  const table = element("table");
  const header = table.createTHead().insertRow();
  const labels = page.columns.map((key) => page.fields.find(([name]) => name === key)?.[1] ?? "Issued on");
  for (const label of ["ID", ...labels, "Actions"]) {
    const th = element("th", label);
    th.scope = "col";
    header.append(th);
  }
  const body = table.createTBody();
  for (const record of visible) {
    const row = body.insertRow();
    row.insertCell().textContent = `#${record.id}`;
    for (const field of page.columns) {
      const value = display(record, field, current);
      const cell = row.insertCell();
      if (field === "status") cell.append(element("span", value, "badge"));
      else cell.textContent = value;
    }
    const actions = row.insertCell();
    actions.className = "actions";
    actions.append(action("Edit", () => openEditor(record)),
      action("Delete", (event) => remove(current, record, event.currentTarget), "danger"));
  }
  results.replaceChildren(table);
}

function openEditor(record) {
  const current = view;
  const { page, rows, lookups } = current;
  editing = { current, record };
  $("#editor-title").textContent = `${record ? "Edit" : "New"} ${page.item}`;
  $("#form-error").textContent = "";
  const fields = [["id", "Record ID", "number"], ...page.fields];
  const missing = [];
  $("#fields").replaceChildren(...fields.map(([name, label, type = "text", optional]) => {
    const field = element("label", label, type === "textarea" ? "wide" : "");
    let input;
    const relatedKey = typeof type === "string" && type.startsWith("@") ? type.slice(1) : null;
    if (relatedKey || Array.isArray(type)) {
      input = element("select");
      input.add(new Option(`Choose ${label.toLowerCase()}`, ""));
      if (relatedKey) {
        for (const item of lookups[relatedKey]) input.add(new Option(relatedLabel(relatedKey, item), item.id));
        if (record && !lookups[relatedKey].some(({ id }) => id === record[name])) {
          input.add(new Option(`#${record[name]}`, record[name]));
        } else if (!lookups[relatedKey].length) missing.push(pages[relatedKey].title);
      } else {
        for (const option of type) input.add(new Option(option, option));
      }
    } else if (type === "textarea") {
      input = element("textarea");
      input.rows = 3;
    } else {
      input = element("input");
      input.type = type;
      if (type === "number") input.min = name === "id" ? 1 : 0;
      if (type === "tel") input.pattern = "[0-9]{10,15}";
      if (type === "time") input.step = 1;
    }
    input.name = name;
    input.required = !optional;
    input.value = record?.[name] ?? (name === "id" ? (rows[0]?.id > 0 ? rows[0].id + 1 : 1) :
      name === "status" ? "scheduled" : "");
    if (record && name === "id") input.readOnly = true;
    field.append(input);
    return field;
  }));
  save.disabled = missing.length > 0;
  if (missing.length) $("#form-error").textContent = `Add records in ${missing.join(" and ")} first.`;
  editor.showModal();
}

async function remove(current, record, button) {
  const { page } = current;
  if (!confirm(`Delete ${page.item} #${record.id}? Related records may also be affected.`)) return;
  button.disabled = true;
  try {
    await request(page, record.id, "DELETE");
    if (view === current) {
      await load();
      if (view.page === page && view.ready) notice.textContent = `Deleted ${page.item} #${record.id}.`;
    }
  } catch (error) {
    if (view === current) notice.textContent = error.message;
  } finally {
    button.disabled = false;
  }
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const { current, record } = editing;
  const { page } = current;
  const data = Object.fromEntries(new FormData(form));
  for (const [name, , type, optional] of [["id", "Record ID", "number"], ...page.fields]) {
    if (type === "number" || (typeof type === "string" && type.startsWith("@"))) data[name] = Number(data[name]);
    else if (optional && !data[name].trim()) data[name] = null;
  }
  saving = true;
  save.disabled = true;
  $("#form-error").textContent = "";
  try {
    await request(page, record?.id ?? page.create, record ? "PUT" : "POST", data);
    editor.close();
    if (view === current) {
      await load();
      if (view.page === page && view.ready) notice.textContent = `Saved ${page.item} #${data.id}.`;
    }
  } catch (error) {
    $("#form-error").textContent = error.message;
  } finally {
    saving = false;
    save.disabled = false;
  }
});

for (const button of form.querySelectorAll("[data-close]")) {
  button.addEventListener("click", () => {
    if (!saving) editor.close();
  });
}
editor.addEventListener("cancel", (event) => {
  if (saving) event.preventDefault();
});
search.addEventListener("input", render);
add.addEventListener("click", () => openEditor());
window.addEventListener("hashchange", load);
load();
