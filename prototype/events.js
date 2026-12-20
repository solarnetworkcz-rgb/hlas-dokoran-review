const list = document.querySelector("#event-list");
const empty = document.querySelector("#event-empty");

const dateFormatter = new Intl.DateTimeFormat("cs-CZ", {
  dateStyle: "full",
  timeStyle: "short",
  timeZone: "Europe/Prague",
});

function renderEvent(event) {
  const item = document.createElement("li");
  const title = document.createElement("h3");
  title.textContent = event.title;
  item.append(title);

  const date = document.createElement("time");
  date.dateTime = event.startAt;
  date.textContent = dateFormatter.format(new Date(event.startAt));
  item.append(date);

  if (event.place) {
    const place = document.createElement("p");
    place.textContent = event.place;
    item.append(place);
  }

  if (event.detailsUrl) {
    const link = document.createElement("a");
    link.href = event.detailsUrl;
    link.textContent = "Podrobnosti a přihlášení";
    item.append(link);
  }
  return item;
}

fetch("content/events.json")
  .then((response) => {
    if (!response.ok) throw new Error("Event data unavailable");
    return response.json();
  })
  .then((events) => {
    if (!Array.isArray(events)) throw new Error("Invalid event data");
    const published = events.filter((event) =>
      event.status === "published" &&
      event.timezone === "Europe/Prague" &&
      typeof event.title === "string" &&
      Number.isFinite(Date.parse(event.startAt)) &&
      /(?:Z|[+-]\d{2}:\d{2})$/.test(event.startAt) &&
      (!event.detailsUrl || /^https:\/\//i.test(event.detailsUrl))
    );
    const now = Date.now();
    const upcoming = published.filter((event) => Date.parse(event.startAt) >= now)
      .sort((a, b) => Date.parse(a.startAt) - Date.parse(b.startAt));
    const archive = published.filter((event) => Date.parse(event.startAt) < now)
      .sort((a, b) => Date.parse(b.startAt) - Date.parse(a.startAt));

    list.replaceChildren(...upcoming.map(renderEvent));
    empty.hidden = upcoming.length > 0;
    if (upcoming.length === 0) {
      empty.textContent = "Ověřené budoucí termíny zatím nejsou zveřejněny.";
    }

    if (archive.length > 0) {
      const heading = document.createElement("h3");
      heading.textContent = "Archiv akcí";
      list.after(heading);
      const archiveList = document.createElement("ol");
      archiveList.className = "event-list";
      archiveList.setAttribute("aria-label", "Archiv zveřejněných akcí");
      archiveList.append(...archive.map(renderEvent));
      heading.after(archiveList);
    }
  })
  .catch(() => {
    empty.textContent = "Kalendář se nepodařilo načíst. Aktuální informace najdete na původním webu.";
  });
