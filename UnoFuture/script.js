const COLOR_META = {};
const NUMBER_META = {};
const ACTION_META = {};
const SLOT_COPY = {};

const SLOT_ORDER = ["past", "present", "future"];
const DAILY_DRAW_STORAGE_KEY = "doomsday_radio.uno_future.daily_draw.v1";
let DECK_CONFIG = null;
let INTERACTION_META = {};

const appState = {
  drawnCards: [],
  assignments: {
    past: null,
    present: null,
    future: null,
  },
  dragCardId: null,
  isFinalized: false,
};

const elements = {
  gameBoard: document.querySelector(".game-board"),
  cardTray: document.getElementById("cardTray"),
  feedbackText: document.getElementById("feedbackText"),
  readingPanel: document.getElementById("readingPanel"),
  readingBody: document.getElementById("readingBody"),
  copyReadingButton: document.getElementById("copyReadingButton"),
  helpButton: document.getElementById("helpButton"),
  closeHelpButton: document.getElementById("closeHelpButton"),
  helpDialog: document.getElementById("helpDialog"),
  dropzones: Array.from(document.querySelectorAll(".dropzone")),
  clearButtons: Array.from(document.querySelectorAll(".slot-clear")),
};
let deckLookup = new Map();

function replaceObjectContents(target, source) {
  Object.keys(target).forEach((key) => delete target[key]);
  Object.assign(target, source);
}

async function loadCardData() {
  const response = await fetch("./uno_cards.json", { cache: "no-cache" });
  if (!response.ok) {
    throw new Error(`Kartendaten konnten nicht geladen werden: HTTP ${response.status}`);
  }

  const payload = await response.json();
  const requiredSections = ["deck", "colors", "numbers", "actions", "slots", "interactions"];
  if (!payload || requiredSections.some((section) => !payload[section])) {
    throw new Error("Kartendaten sind unvollstaendig.");
  }

  DECK_CONFIG = payload.deck;
  INTERACTION_META = payload.interactions;
  replaceObjectContents(COLOR_META, payload.colors);
  replaceObjectContents(NUMBER_META, payload.numbers);
  replaceObjectContents(ACTION_META, payload.actions);
  replaceObjectContents(SLOT_COPY, payload.slots);
}

function createEmptyAssignments() {
  return {
    past: null,
    present: null,
    future: null,
  };
}

function buildDeck() {
  if (!DECK_CONFIG) {
    throw new Error("Kartendaten wurden noch nicht geladen.");
  }

  const deck = [];

  DECK_CONFIG.colors.forEach((color) => {
    DECK_CONFIG.numbers.forEach((value) => {
      deck.push({
        id: `${color}-${value}`,
        type: "number",
        color,
        value: Number(value),
      });
    });

    DECK_CONFIG.actions.forEach((action) => {
      deck.push({
        id: `${color}-${action}`,
        type: "action",
        color,
        action,
      });
    });
  });

  DECK_CONFIG.wild_actions.forEach((action) => {
    deck.push({ id: action, type: "action", color: "wild", action });
  });

  if (new Set(deck.map((card) => card.id)).size !== deck.length) {
    throw new Error("Kartendaten enthalten doppelte Karten-IDs.");
  }

  return deck;
}

function shuffle(array) {
  const copy = [...array];
  for (let index = copy.length - 1; index > 0; index -= 1) {
    const swapIndex = Math.floor(Math.random() * (index + 1));
    [copy[index], copy[swapIndex]] = [copy[swapIndex], copy[index]];
  }
  return copy;
}

function getLocalDateKey() {
  const now = new Date();
  const year = now.getFullYear();
  const month = String(now.getMonth() + 1).padStart(2, "0");
  const day = String(now.getDate()).padStart(2, "0");
  return `${year}-${month}-${day}`;
}

function createDeckLookup() {
  return new Map(buildDeck().map((card) => [card.id, card]));
}

function restoreCardsFromIds(cardIds) {
  if (!Array.isArray(cardIds) || cardIds.length !== 3) {
    return null;
  }

  const lookup = createDeckLookup();
  const cards = cardIds.map((id) => lookup.get(id)).filter(Boolean);

  if (cards.length !== 3) {
    return null;
  }

  return cards;
}

function restoreAssignments(rawAssignments, cards) {
  const emptyAssignments = createEmptyAssignments();
  if (!rawAssignments || typeof rawAssignments !== "object") {
    return emptyAssignments;
  }

  const allowedCardIds = new Set(cards.map((card) => card.id));
  const usedCardIds = new Set();

  SLOT_ORDER.forEach((slot) => {
    const value = rawAssignments[slot];
    if (typeof value !== "string" || !allowedCardIds.has(value) || usedCardIds.has(value)) {
      return;
    }

    emptyAssignments[slot] = value;
    usedCardIds.add(value);
  });

  return emptyAssignments;
}

function readDailyDrawPayload() {
  try {
    const rawValue = localStorage.getItem(DAILY_DRAW_STORAGE_KEY);
    if (!rawValue) {
      return null;
    }

    const payload = JSON.parse(rawValue);
    if (!payload || typeof payload !== "object") {
      return null;
    }

    if (payload.dateKey !== getLocalDateKey()) {
      return null;
    }

    const cards = restoreCardsFromIds(payload.cardIds);
    if (!cards) {
      return null;
    }

    const assignments = restoreAssignments(payload.assignments, cards);
    const isFinalized = Boolean(payload.isFinalized) && SLOT_ORDER.every((slot) => Boolean(assignments[slot]));

    return {
      dateKey: payload.dateKey,
      cards,
      assignments,
      isFinalized,
    };
  } catch {
    return null;
  }
}

function saveDailyDrawPayload(cards, assignments = createEmptyAssignments(), isFinalized = false) {
  try {
    localStorage.setItem(
      DAILY_DRAW_STORAGE_KEY,
      JSON.stringify({
        dateKey: getLocalDateKey(),
        cardIds: cards.map((card) => card.id),
        assignments,
        isFinalized,
      })
    );
  } catch {
    // If storage is blocked, gameplay continues without daily persistence.
  }
}

function getCardLabel(card) {
  if (card.type === "number") {
    return `${COLOR_META[card.color].label} ${card.value}`;
  }

  if (card.color === "wild") {
    return ACTION_META[card.action].label;
  }

  return `${COLOR_META[card.color].label} ${ACTION_META[card.action].label}`;
}

function getCardCenterLabel(card) {
  if (card.type === "action") {
    return ACTION_META[card.action].label;
  }

  return getCardLabel(card);
}

function getCardSubtitle(card) {
  if (card.type === "number") {
    return NUMBER_META[card.value].meaning;
  }

  return ACTION_META[card.action].meaning;
}

function getCardGlyph(card) {
  if (card.type === "number") {
    return NUMBER_META[card.value].label;
  }

  return ACTION_META[card.action].glyph;
}

function getTemporalRank(card) {
  const colorBias = COLOR_META[card.color].bias;

  if (card.type === "number") {
    return card.value + colorBias;
  }

  return ACTION_META[card.action].rank + colorBias;
}

function findCard(cardId) {
  return appState.drawnCards.find((card) => card.id === cardId) || deckLookup.get(cardId) || null;
}

function findAssignedSlot(cardId) {
  return (
    Object.entries(appState.assignments).find(([, assignedCardId]) => assignedCardId === cardId)?.[0] ||
    null
  );
}

function areAllSlotsFilled() {
  return SLOT_ORDER.every((slot) => Boolean(appState.assignments[slot]));
}

function resetAssignments() {
  appState.assignments = createEmptyAssignments();
  appState.isFinalized = false;
  hideReading();
}

function setFeedback(text, tone = "neutral") {
  elements.feedbackText.textContent = text;
  elements.feedbackText.classList.remove("is-error", "is-success");

  if (tone === "error") {
    elements.feedbackText.classList.add("is-error");
  }

  if (tone === "success") {
    elements.feedbackText.classList.add("is-success");
  }
}

function hideReading() {
  elements.readingPanel.classList.add("is-hidden");
  elements.readingBody.innerHTML = "";
  elements.copyReadingButton.classList.add("is-hidden");
}

function syncGameVisibility() {
  const shouldHideBoard = appState.isFinalized;
  elements.gameBoard.classList.toggle("is-hidden", shouldHideBoard);
  elements.feedbackText.classList.toggle("is-hidden", shouldHideBoard);
}

function drawRun(
  feedbackText = "Deine heutige Ziehung ist gesetzt. Ordne die Karten den Kategorien Vergangenheit, Gegenwart und Zukunft zu."
) {
  const deck = shuffle(buildDeck());
  appState.drawnCards = shuffle(deck.slice(0, 3));
  resetAssignments();
  saveDailyDrawPayload(appState.drawnCards, appState.assignments, appState.isFinalized);
  syncGameVisibility();
  setFeedback(feedbackText);
  render();
}

function initializeDailyDraw() {
  const dailyPayload = readDailyDrawPayload();
  if (dailyPayload) {
    appState.drawnCards = dailyPayload.cards;
    appState.assignments = dailyPayload.assignments;
    appState.isFinalized = dailyPayload.isFinalized;
    render();

    if (appState.isFinalized) {
      revealReading();
      setFeedback("Die heutige Auswertung ist abgeschlossen. Morgen startet eine neue Ziehung.");
    } else {
      hideReading();
      setFeedback("Heute ist deine Ziehung bereits gesetzt. Ordne die Karten Vergangenheit, Gegenwart und Zukunft zu.");
    }

    syncGameVisibility();
    return;
  }

  drawRun();
}

function getCardMarkup(card, assignmentLabel) {
  const glyph = getCardGlyph(card);
  const slotBadge = assignmentLabel
    ? `<span class="card-assignment">${assignmentLabel}</span>`
    : `<span class="card-assignment is-empty">Frei</span>`;

  return `
    <div class="card-shell">
      <div class="card-corners">
        <div class="card-corner">
          <span class="card-rank">${glyph}</span>
          <span class="card-color">${COLOR_META[card.color].label}</span>
        </div>
        <div class="card-corner is-mirrored">
          <span class="card-rank">${glyph}</span>
          <span class="card-color">${COLOR_META[card.color].label}</span>
        </div>
      </div>
      <div class="card-core">
        <div class="card-center-mark">${glyph}</div>
        <div class="card-name">${getCardCenterLabel(card)}</div>
      </div>
      <div class="card-meta">
        <p class="card-subline">${getCardSubtitle(card)}</p>
        ${slotBadge}
      </div>
    </div>
  `;
}

function createCardElement(card, origin = "tray") {
  const isSource = origin === "tray";
  const element = document.createElement("div");
  const assignmentLabel = "";

  if (isSource && !appState.isFinalized) {
    element.draggable = true;
  }

  element.className = `oracle-card color-${card.color} ${isSource ? "is-source" : "is-copy"}`;
  element.dataset.cardId = card.id;
  element.setAttribute("aria-label", getCardLabel(card));

  if (isSource && appState.isFinalized) {
    element.classList.add("is-locked");
  }

  element.innerHTML = getCardMarkup(card, assignmentLabel);

  if (!isSource) {
    return element;
  }

  element.addEventListener("dragstart", (event) => {
    if (appState.isFinalized) {
      event.preventDefault();
      return;
    }

    appState.dragCardId = card.id;
    element.classList.add("is-dragging");
    event.dataTransfer.effectAllowed = "copy";
    event.dataTransfer.setData("text/plain", card.id);
  });

  element.addEventListener("dragend", () => {
    appState.dragCardId = null;
    element.classList.remove("is-dragging");
    elements.dropzones.forEach((dropzone) => dropzone.classList.remove("is-hovered"));
  });

  return element;
}

function renderTray() {
  elements.cardTray.innerHTML = "";
  appState.drawnCards.forEach((card, index) => {
    const row = document.createElement("div");
    row.className = "tray-row";

    const label = document.createElement("p");
    label.className = "tray-row-label";
    label.textContent = `Karte ${index + 1}`;

    row.appendChild(label);
    row.appendChild(createCardElement(card, "tray"));
    elements.cardTray.appendChild(row);
  });
}

function renderDropzones() {
  elements.dropzones.forEach((dropzone) => {
    const slot = dropzone.dataset.slot;
    const cardId = appState.assignments[slot];

    dropzone.innerHTML = "";
    dropzone.classList.toggle("has-card", Boolean(cardId));

    if (!cardId) {
      return;
    }

    const card = findCard(cardId);
    if (card) {
      dropzone.appendChild(createCardElement(card, "slot"));
    }
  });

  elements.clearButtons.forEach((button) => {
    const slot = button.dataset.clearSlot;
    button.classList.toggle("is-hidden", appState.isFinalized || !appState.assignments[slot]);
  });
}

function render() {
  renderTray();
  renderDropzones();
}

function assignCard(cardId, targetSlot) {
  if (appState.isFinalized) {
    return;
  }

  const card = findCard(cardId);
  if (!card) {
    return;
  }

  const previousSlot = findAssignedSlot(cardId);
  if (previousSlot && previousSlot !== targetSlot) {
    appState.assignments[previousSlot] = null;
  }

  appState.assignments[targetSlot] = cardId;
  render();
  saveDailyDrawPayload(appState.drawnCards, appState.assignments, appState.isFinalized);
  syncReading(`${getCardLabel(card)} liegt jetzt auf ${SLOT_COPY[targetSlot].label}.`);
}

function clearSlot(slot) {
  if (appState.isFinalized) {
    return;
  }

  if (!appState.assignments[slot]) {
    return;
  }

  const card = findCard(appState.assignments[slot]);
  appState.assignments[slot] = null;
  hideReading();
  render();
  saveDailyDrawPayload(appState.drawnCards, appState.assignments, appState.isFinalized);
  setFeedback(`${getCardLabel(card)} wurde aus ${SLOT_COPY[slot].label} entfernt.`);
}

function getRankBand(rank) {
  if (rank >= 8.2) {
    return "kritischer Hochdruck";
  }

  if (rank >= 6.4) {
    return "angespannte Verdichtung";
  }

  if (rank >= 4.6) {
    return "instabile Balance";
  }

  return "niedrige Hitze mit Nachhall";
}

function getColorLayer(color) {
  return COLOR_META[color];
}

function getCardDepthLayer(card) {
  if (card.type === "number") {
    if (card.value <= 2) {
      return {
        core: "Ein früher Kern meldet sich: Ursprung, Bindung und alte Prägung.",
        shadow: "Was klein begann, kann heute noch unbemerkt die Richtung diktieren.",
        lever: "Anfang sauber benennen, bevor neue Schritte geplant werden.",
      };
    }

    if (card.value <= 5) {
      return {
        core: "Mittelfeld-Energie: Bewegung, Reibung und laufende Neuordnung.",
        shadow: "Zu viele parallele Reize zerstreuen Kraft und Zeit.",
        lever: "Eine Priorität wählen und den Rest nachziehen.",
      };
    }

    if (card.value <= 7) {
      return {
        core: "Verdichtungszone: Verantwortung, Reife und Konsequenzdruck.",
        shadow: "Pflichtgefühl kann in starre Selbstkontrolle kippen.",
        lever: "Verantwortung teilen, ohne die Richtung aus der Hand zu geben.",
      };
    }

    return {
      core: "Spätphase: Abschlusskraft, Bilanz und irreversible Wirkung.",
      shadow: "Der Wunsch nach Endpunkt kann unnötig harte Schnitte erzwingen.",
      lever: "Abschließen, aber Restschäden aktiv mitdenken.",
    };
  }

  return {
    skip: {
      core: "Aussetzen markiert eine Blockade, die nicht mehr ignoriert werden kann.",
      shadow: "Stillstand wird bequem und frisst Handlungsfähigkeit.",
      lever: "Blockade benennen und ein kleines Gegenritual starten.",
    },
    draw2: {
      core: "Zieh 2 zeigt Zusatzlast: etwas kommt von außen oben drauf.",
      shadow: "Fremde Last wird als eigene Schuld missverstanden.",
      lever: "Last aufteilen und klare Grenzen gegenüber Forderungen setzen.",
    },
    reverse: {
      core: "Richtungswechsel fordert Perspektivtausch statt sturem Vorwärts.",
      shadow: "Panikhafte Kehrtwende zerstört Vertrauen.",
      lever: "Tempo rausnehmen und Kurskorrektur begründen.",
    },
    wild: {
      core: "Joker öffnet ein freies Fenster: Entscheidung erzeugt Realität.",
      shadow: "Offenheit ohne Haltung zerfasert jeden Plan.",
      lever: "Erst Linie festlegen, dann Farbe bekennen.",
    },
    wild4: {
      core: "Joker +4 zeigt Machtkampf mit hohen Folgekosten.",
      shadow: "Durchsetzen um jeden Preis hinterlässt verbrannte Erde.",
      lever: "Kante zeigen, aber Eskalationsgrenzen bewusst definieren.",
    },
  }[card.action];
}

function getSlotDirective(slot, card, rank) {
  const metadata = card.type === "number" ? NUMBER_META[card.value] : ACTION_META[card.action];
  return metadata[slot];
}

function getTransitionInsight(fromCard, toCard, fromSlot, toSlot) {
  const fromRank = getTemporalRank(fromCard);
  const toRank = getTemporalRank(toCard);
  const delta = toRank - fromRank;
  let movement;

  if (delta >= 1.5) {
    movement = "Der Druck nimmt deutlich zu.";
  } else if (delta <= -1.5) {
    movement = "Der Druck nimmt deutlich ab.";
  } else {
    movement = "Die Spannung bleibt in etwa auf gleichem Niveau.";
  }

  const sameColor =
    fromCard.color === toCard.color
      ? ` Die Farbe ${COLOR_META[fromCard.color].label} bleibt der leitende Kanal.`
      : "";

  const typeSwitch =
    fromCard.type !== toCard.type
      ? " Der Modus wechselt zwischen Struktur und Ereignis, daher braucht es Anpassung im Tempo."
      : "";

  return `${SLOT_COPY[fromSlot].label} -> ${SLOT_COPY[toSlot].label}: ${movement}${sameColor}${typeSwitch}`;
}

function getPatternInsight(cards) {
  const colorCounts = cards.reduce((acc, card) => {
    acc[card.color] = (acc[card.color] || 0) + 1;
    return acc;
  }, {});
  const dominantEntry = Object.entries(colorCounts).sort((a, b) => b[1] - a[1])[0];
  const actionCount = cards.filter((card) => card.type === "action").length;
  const numberCount = cards.length - actionCount;
  const maxRank = Math.max(...cards.map((card) => getTemporalRank(card)));
  const minRank = Math.min(...cards.map((card) => getTemporalRank(card)));
  const spread = maxRank - minRank;
  const hasWild = cards.some((card) => card.color === "wild");
  const lines = [];

  if (dominantEntry?.[1] >= 2) {
    lines.push(
      `Dominanter Farbkanal: ${COLOR_META[dominantEntry[0]].label} liegt mehrfach auf der Zeitlinie und verstaerkt ein Hauptmotiv.`
    );
    lines.push(INTERACTION_META.same_color);
  } else {
    lines.push("Farbbild breit gestreut: Mehrere Motive konkurrieren gleichzeitig um Prioritaet.");
  }

  if (actionCount >= 2) {
    lines.push(INTERACTION_META.action_majority);
  } else if (numberCount === 3) {
    lines.push(INTERACTION_META.all_numbers);
  } else {
    lines.push("Gemischtes Feld: Struktur und Ausloeser greifen gleichzeitig ineinander.");
  }

  if (spread >= 3.2) {
    lines.push("Grosse Spannweite zwischen den Slots: Reibung entsteht vor allem durch Tempo- und Intensitaetswechsel.");
  } else {
    lines.push("Kleine Spannweite: Das Thema bleibt konstant und fordert Ausdauer statt Adrenalin.");
  }

  if (hasWild) {
    lines.push("Joker-Energie im Feld: Entscheidungskraft wird wichtiger als perfekte Vorhersage.");
  }

  const symbols = cards.map((card) => (card.type === "number" ? card.value : card.action));
  if (new Set(symbols).size !== symbols.length) {
    lines.push(INTERACTION_META.same_symbol);
  }

  const numberValues = cards.filter((card) => card.type === "number").map((card) => card.value);
  const ascending = [...numberValues].sort((left, right) => left - right);
  const descending = [...ascending].reverse();
  if (numberValues.length === 3 && new Set(numberValues).size === 3) {
    if (numberValues.every((value, index) => value === ascending[index])) {
      lines.push(INTERACTION_META.ascending_numbers);
    } else if (numberValues.every((value, index) => value === descending[index])) {
      lines.push(INTERACTION_META.descending_numbers);
    }
  }

  const actions = new Set(cards.filter((card) => card.type === "action").map((card) => card.action));
  if (actions.has("reverse") && actions.size >= 2) {
    lines.push(INTERACTION_META.reverse_pair);
  }
  if (actions.has("skip") && actions.has("draw2")) {
    lines.push(INTERACTION_META.skip_draw2);
  }
  if (actions.has("wild4")) {
    lines.push(INTERACTION_META.wild4_any);
  }
  if (cards[1].color === "wild") {
    lines.push(INTERACTION_META.wild_present);
  }
  if (cards[2].color === "wild") {
    lines.push(INTERACTION_META.wild_future);
  }

  return lines.join(" ");
}

function getCombinedOmen(cards) {
  const [pastCard, presentCard, futureCard] = cards;
  const colors = cards.map((card) => COLOR_META[card.color].label).join(" / ");
  const weight = cards.reduce((sum, card) => sum + getTemporalRank(card), 0) / cards.length;
  const pastRank = getTemporalRank(pastCard);
  const presentRank = getTemporalRank(presentCard);
  const futureRank = getTemporalRank(futureCard);
  const trend =
    futureRank - presentRank > 1
      ? "vorwaerts in eine schaerfere Phase"
      : futureRank - presentRank < -1
      ? "in eine kontrollierbarere Phase"
      : "in eine Phase mit aehnlichem Druckniveau";

  if (weight >= 7.4) {
    return `Die Zeitlinie steht unter hohem Druck. ${colors} wirken wie ein Signal fuer harte Entscheidungen. Der Verlauf zieht ${trend}. Vergangenheit (${getRankBand(
      pastRank
    )}), Gegenwart (${getRankBand(presentRank)}) und Zukunft (${getRankBand(
      futureRank
    )}) bilden eine Kette, die schnelle, klare Prioritaeten fordert.`;
  }

  if (weight >= 5.1) {
    return `Die Karten halten eine gespannte Mitte. ${colors} lassen Spielraum, aber keine Bequemlichkeit. Der Verlauf zieht ${trend}; entscheidend ist, ob du Reaktion oder Richtung priorisierst.`;
  }

  return `Die Linie zieht aus alten Resten Kraft. ${colors} zeigen eher Nachwirkung als Schock. Der Verlauf zieht ${trend}, deshalb zaehlt saubere Stabilisierung mehr als dramatische Wende.`;
}

function buildReading(cards) {
  const slotArticles = SLOT_ORDER.map((slot, index) => {
      const card = cards[index];
      const slotMeta = SLOT_COPY[slot];
      const rank = getTemporalRank(card);
      const temporalText =
        card.type === "number" ? NUMBER_META[card.value].meaning : ACTION_META[card.action].meaning;
      const colorLayer = getColorLayer(card.color);
      const depthLayer = getCardDepthLayer(card);
      const slotDirective = getSlotDirective(slot, card, rank);

      return `
        <article>
          <strong>${slotMeta.label} - ${getCardLabel(card)}</strong>
          <p>${slotMeta.intro}</p>
          <p>${COLOR_META[card.color].meaning} ${temporalText} Das klingt ${COLOR_META[card.color].omen}.</p>
          <p>Tiefenlesung: ${depthLayer.core} Schatten: ${depthLayer.shadow} Hebel: ${depthLayer.lever}</p>
          <p>Signalstufe: ${getRankBand(rank)}. Farbwarnung: ${colorLayer.shadow} Gegenmittel: ${colorLayer.lever}</p>
          <p>${slotDirective}</p>
        </article>
      `;
    });

  const transitionPastToPresent = getTransitionInsight(cards[0], cards[1], "past", "present");
  const transitionPresentToFuture = getTransitionInsight(cards[1], cards[2], "present", "future");
  const patternInsight = getPatternInsight(cards);

  return slotArticles
    .concat(
      `<article>
        <strong>Gesamtschau</strong>
        <p>${getCombinedOmen(cards)}</p>
        <p>${transitionPastToPresent}</p>
        <p>${transitionPresentToFuture}</p>
        <p>${patternInsight}</p>
        <p>Uno Future meldet damit keinen Trost, sondern eine Richtung. Der Rest liegt wie immer bei denen, die trotzdem weitermachen.</p>
      </article>`
    )
    .join("");
}

function revealReading() {
  const orderedCards = SLOT_ORDER.map((slot) => findCard(appState.assignments[slot]));
  elements.readingBody.innerHTML = buildReading(orderedCards);
  elements.readingPanel.classList.remove("is-hidden");
  elements.copyReadingButton.classList.remove("is-hidden");
}

function getReadingTextForClipboard() {
  const articles = Array.from(elements.readingBody.querySelectorAll("article"));

  if (articles.length === 0) {
    return "";
  }

  return articles
    .map((article) => {
      const lines = [];
      const heading = article.querySelector("strong")?.textContent?.trim();

      if (heading) {
        lines.push(heading);
      }

      article.querySelectorAll("p").forEach((paragraph) => {
        const text = paragraph.textContent.trim();
        if (text) {
          lines.push(text);
        }
      });

      return lines.join("\n");
    })
    .join("\n\n");
}

function fallbackCopyText(text) {
  const textArea = document.createElement("textarea");
  textArea.value = text;
  textArea.setAttribute("readonly", "readonly");
  textArea.style.position = "absolute";
  textArea.style.left = "-9999px";
  document.body.appendChild(textArea);
  textArea.select();

  let success = false;
  try {
    success = document.execCommand("copy");
  } catch {
    success = false;
  }

  document.body.removeChild(textArea);
  return success;
}

async function copyReadingToClipboard() {
  const fullReadingText = getReadingTextForClipboard();

  if (!fullReadingText) {
    setFeedback("Noch keine Auswertung vorhanden, die kopiert werden kann.", "error");
    return;
  }

  try {
    if (navigator.clipboard?.writeText) {
      await navigator.clipboard.writeText(fullReadingText);
    } else if (!fallbackCopyText(fullReadingText)) {
      throw new Error("Fallback copy failed");
    }

    setFeedback("Auswertung komplett kopiert: alle drei Kategorien und die Gesamtschau.", "success");
  } catch {
    setFeedback("Kopieren fehlgeschlagen. Bitte Browser-Berechtigung fuer die Zwischenablage pruefen.", "error");
  }
}

function syncReading(actionMessage = "") {
  if (!areAllSlotsFilled()) {
    hideReading();
    syncGameVisibility();
    setFeedback(
      actionMessage ||
        "Ordne die drei Karten Vergangenheit, Gegenwart und Zukunft zu. Sobald alle drei Kategorien belegt sind, startet die Analyse automatisch."
    );
    return;
  }

  appState.isFinalized = true;
  render();
  revealReading();
  syncGameVisibility();
  saveDailyDrawPayload(appState.drawnCards, appState.assignments, appState.isFinalized);
  setFeedback(
    "Alle drei Kategorien sind belegt. Uno Future startet jetzt die Analyse. Diese Legung ist jetzt fix.",
    "success"
  );
}

function initDropzones() {
  elements.dropzones.forEach((dropzone) => {
    dropzone.addEventListener("dragover", (event) => {
      if (appState.isFinalized) {
        return;
      }

      event.preventDefault();
      dropzone.classList.add("is-hovered");
    });

    dropzone.addEventListener("dragleave", () => {
      dropzone.classList.remove("is-hovered");
    });

    dropzone.addEventListener("drop", (event) => {
      if (appState.isFinalized) {
        return;
      }

      event.preventDefault();
      dropzone.classList.remove("is-hovered");
      const cardId = event.dataTransfer.getData("text/plain") || appState.dragCardId;
      if (cardId) {
        assignCard(cardId, dropzone.dataset.slot);
      }
    });
  });
}

function initButtons() {
  elements.copyReadingButton.addEventListener("click", () => {
    copyReadingToClipboard();
  });

  elements.clearButtons.forEach((button) => {
    button.addEventListener("click", () => clearSlot(button.dataset.clearSlot));
  });
}

function openHelpDialog() {
  if (elements.helpDialog.hasAttribute("open")) {
    return;
  }

  if (typeof elements.helpDialog.showModal === "function") {
    elements.helpDialog.showModal();
    return;
  }

  elements.helpDialog.setAttribute("open", "open");
}

function closeHelpDialog() {
  if (!elements.helpDialog.hasAttribute("open")) {
    return;
  }

  if (typeof elements.helpDialog.close === "function") {
    elements.helpDialog.close();
    return;
  }

  elements.helpDialog.removeAttribute("open");
}

function initHelpDialog() {
  elements.helpButton.addEventListener("click", () => openHelpDialog());
  elements.closeHelpButton.addEventListener("click", () => closeHelpDialog());

  elements.helpDialog.addEventListener("click", (event) => {
    const bounds = elements.helpDialog.getBoundingClientRect();
    const clickedOutside =
      event.clientX < bounds.left ||
      event.clientX > bounds.right ||
      event.clientY < bounds.top ||
      event.clientY > bounds.bottom;

    if (clickedOutside) {
      closeHelpDialog();
    }
  });
}

async function init() {
  try {
    await loadCardData();
    deckLookup = createDeckLookup();
  } catch (error) {
    console.error(error);
    setFeedback("Die Kartendaten konnten nicht geladen werden. Bitte lade die Seite neu.", "error");
    return;
  }

  initDropzones();
  initButtons();
  initHelpDialog();
  initializeDailyDraw();
}

void init();
