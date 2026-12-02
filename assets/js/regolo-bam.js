// Regolo Ostetrico Digitale - versioni EN / FIL (Bahai Arugaan Ni Maria)
// Il calcolo può partire da tre campi, che restano sempre sincronizzati tra loro e con la ruota:
//   1) data dell'ultima mestruazione (o rotazione della ruota)
//   2) data presunta del parto      -> ultima mestruazione = parto - 280 giorni
//   3) settimane + giorni attuali   -> ultima mestruazione = oggi - (settimane * 7 + giorni)
// La pagina italiana usa ancora regolo-digitale.js.

(function () {
  const I18N = {
    en: {
      flatpickrLocale: "default",
      months: ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
      by: (a) => "by " + a,
      between: (a, b) => "approximately between " + a + " and " + b,
      from: (a) => "from " + a,
      atWeeks: (w, d) => `at ${w} weeks + ${d} days`,
      range: (a, b) => `typical range: ${a} – ${b}`,
      tooEarly: "available from week 10",
      afterTerm: "week 40 reached: the growth charts end here",
    },
    fil: {
      // flatpickr non ha una traduzione ufficiale in filippino
      flatpickrLocale: {
        weekdays: {
          shorthand: ["Lin", "Lun", "Mar", "Miy", "Huw", "Biy", "Sab"],
          longhand: ["Linggo", "Lunes", "Martes", "Miyerkules", "Huwebes", "Biyernes", "Sabado"],
        },
        months: {
          shorthand: ["Ene", "Peb", "Mar", "Abr", "May", "Hun", "Hul", "Ago", "Set", "Okt", "Nob", "Dis"],
          longhand: ["Enero", "Pebrero", "Marso", "Abril", "Mayo", "Hunyo", "Hulyo", "Agosto", "Setyembre", "Oktubre", "Nobyembre", "Disyembre"],
        },
        firstDayOfWeek: 0,
        rangeSeparator: " hanggang ",
      },
      months: ["Enero", "Pebrero", "Marso", "Abril", "Mayo", "Hunyo", "Hulyo", "Agosto", "Setyembre", "Oktubre", "Nobyembre", "Disyembre"],
      by: (a) => "hanggang " + a,
      between: (a, b) => "humigit-kumulang mula " + a + " hanggang " + b,
      from: (a) => "simula " + a,
      atWeeks: (w, d) => `sa ${w} linggo at ${d} araw`,
      range: (a, b) => `karaniwang saklaw: ${a} – ${b}`,
      tooEarly: "makikita simula sa ika-10 linggo",
      afterTerm: "naabot na ang ika-40 linggo: dito nagtatapos ang growth chart",
    },
  };
  const lang = (document.documentElement.lang || "en").toLowerCase().split("-")[0];
  const T = I18N[lang] || I18N.en;

  // --- utilità date (sempre a mezzanotte locale, differenze in giorni di calendario)
  const DEG_PER_DAY = 360 / 365;
  const startOfDay = (d) => new Date(d.getFullYear(), d.getMonth(), d.getDate());
  const addDays = (d, n) => {
    const r = startOfDay(d);
    r.setDate(r.getDate() + n);
    return r;
  };
  const daysBetween = (a, b) =>
    Math.round((Date.UTC(b.getFullYear(), b.getMonth(), b.getDate()) - Date.UTC(a.getFullYear(), a.getMonth(), a.getDate())) / 86400000);
  // --- peso fetale stimato: Hadlock et al., Radiology 1991 (grammi, settimane 10-40)
  //     [10° percentile, 50° percentile, 90° percentile]
  const HADLOCK = {
    10: [26, 35, 44], 11: [34, 45, 56], 12: [43, 58, 73], 13: [55, 73, 91], 14: [70, 93, 116],
    15: [88, 117, 146], 16: [110, 146, 183], 17: [136, 181, 226], 18: [167, 223, 279], 19: [205, 273, 341],
    20: [248, 331, 414], 21: [299, 399, 499], 22: [359, 478, 598], 23: [426, 568, 710], 24: [503, 670, 838],
    25: [589, 785, 981], 26: [685, 913, 1141], 27: [791, 1055, 1319], 28: [908, 1210, 1513], 29: [1034, 1379, 1724],
    30: [1169, 1559, 1949], 31: [1313, 1751, 2189], 32: [1465, 1953, 2441], 33: [1622, 2162, 2703], 34: [1783, 2377, 2971],
    35: [1946, 2595, 3244], 36: [2110, 2813, 3516], 37: [2271, 3028, 3785], 38: [2427, 3236, 4045], 39: [2576, 3435, 4294],
    40: [2714, 3619, 4524],
  };
  // interpolazione lineare giorno per giorno tra due settimane
  function estimateWeight(days) {
    const w = Math.floor(days / 7);
    if (w < 10 || days > 280) return null;
    if (w >= 40) return HADLOCK[40];
    const f = (days % 7) / 7;
    return HADLOCK[w].map((v, i) => v + (HADLOCK[w + 1][i] - v) * f);
  }
  const grams = (g) => {
    const v = Math.round(g);
    if (v >= 1000) return (v / 1000).toLocaleString(lang === "fil" ? "en-PH" : "en-GB", { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + " kg";
    return v + " g";
  };
  const pounds = (g) => {
    const oz = Math.round(g / 28.3495);
    return oz >= 16 ? `${Math.floor(oz / 16)} lb ${oz % 16} oz` : `${oz} oz`;
  };

  const formatDate = (d) => `${String(d.getDate()).padStart(2, "0")} ${T.months[d.getMonth()]} ${d.getFullYear()}`;

  // --- elementi
  const wheel = document.getElementById("innerCircle");
  const lmpInput = document.getElementById("data-output");
  const dueInput = document.getElementById("dueDateInput");
  const weeksInput = document.getElementById("inputWeeks");
  const daysInput = document.getElementById("inputDays");
  const weeksForm = document.getElementById("weeksForm");
  const out = (id) => document.getElementById(id);
  const clickSound = new Audio("/assets/sounds/regolo-sound.mp3");

  // --- stato
  let lmp = null; // ultima mestruazione: vuota finché l'utente non compila un campo o gira la ruota
  let baseYear = new Date().getFullYear(); // la rotazione è misurata dal 1° gennaio di questo anno
  let rotation = 0; // rotazione "logica" in gradi (giorni dal 1° gennaio * 360/365)
  let visualOffset = 0; // giri interi aggiunti solo alla grafica, per animare sul percorso più breve

  const fpOptions = { locale: T.flatpickrLocale, altInput: true, altFormat: "d F Y", dateFormat: "Y-m-d", altInputClass: "bam-input", disableMobile: true };
  const lmpPicker = flatpickr(lmpInput, {
    ...fpOptions,
    onChange: ([d]) => d && setLmp(d, true),
  });
  const duePicker = flatpickr(dueInput, {
    ...fpOptions,
    onChange: ([d]) => d && setLmp(addDays(d, -280), true),
  });

  const RESULT_IDS = ["firstTrimesterScan", "morphologicalScan", "fetalPresentationControl", "week37", "week42"];

  function render() {
    if (!lmp) {
      lmpPicker.clear(false);
      duePicker.clear(false);
      weeksInput.value = "";
      daysInput.value = "";
      RESULT_IDS.forEach((id) => (out(id).innerText = "–"));
      renderWeight(null);
      return;
    }
    lmpPicker.setDate(lmp, false);
    duePicker.setDate(addDays(lmp, 280), false);

    const elapsed = daysBetween(lmp, startOfDay(new Date()));
    if (document.activeElement !== weeksInput && document.activeElement !== daysInput) {
      const valid = elapsed >= 0;
      weeksInput.value = valid ? Math.floor(elapsed / 7) : "";
      daysInput.value = valid ? elapsed % 7 : "";
    }

    out("firstTrimesterScan").innerText = T.by(formatDate(addDays(lmp, 90))); // 12+6
    out("morphologicalScan").innerText = T.between(formatDate(addDays(lmp, 133)), formatDate(addDays(lmp, 154))); // 19-22
    out("fetalPresentationControl").innerText = T.from(formatDate(addDays(lmp, 224))); // 32+0
    out("week37").innerText = formatDate(addDays(lmp, 259)); // 37+0
    out("week42").innerText = formatDate(addDays(lmp, 294)); // 42+0
    renderWeight(elapsed);
  }

  function renderWeight(days) {
    const value = out("weightValue");
    const detail = out("weightDetail");
    if (days === null || days < 0 || days > 294) {
      value.innerText = "–";
      detail.innerText = "";
      return;
    }
    const at = T.atWeeks(Math.floor(days / 7), days % 7);
    const est = estimateWeight(days);
    if (!est) {
      value.innerText = "–";
      detail.innerText = days < 70 ? `${at} · ${T.tooEarly}` : `${at} · ${T.afterTerm}`;
      return;
    }
    value.innerText = `≈ ${grams(est[1])} (${pounds(est[1])})`;
    detail.innerText = `${at} · ${T.range(grams(est[0]), grams(est[2]))}`;
  }

  function applyRotation(animate) {
    wheel.classList.toggle("is-animating", !!animate);
    wheel.style.transform = `rotate(${rotation + visualOffset}deg)`;
  }

  // Imposta l'ultima mestruazione da un campo (data, parto, settimane) e allinea la ruota
  function setLmp(date, animate) {
    const current = rotation + visualOffset;
    lmp = startOfDay(date);
    baseYear = lmp.getFullYear();
    rotation = daysBetween(new Date(baseYear, 0, 1), lmp) * DEG_PER_DAY;
    visualOffset = 360 * Math.round((current - rotation) / 360);
    applyRotation(animate);
    render();
  }

  // Ruota trascinata: aggiorna la data in base alla rotazione
  function rotateBy(delta) {
    rotation += delta;
    applyRotation(false);
    const d = addDays(new Date(baseYear, 0, 1), Math.round(rotation / DEG_PER_DAY));
    if (!lmp || d.getTime() !== lmp.getTime()) {
      lmp = d;
      render();
      clickSound.currentTime = 0;
      clickSound.play().catch(() => {});
    }
  }

  // --- calcolo da settimane + giorni
  weeksForm.addEventListener("submit", (e) => {
    e.preventDefault();
    if (weeksInput.value === "" && daysInput.value === "") return; // niente da calcolare
    const w = Math.min(44, Math.max(0, parseInt(weeksInput.value, 10) || 0));
    const d = Math.min(6, Math.max(0, parseInt(daysInput.value, 10) || 0));
    weeksInput.blur();
    daysInput.blur();
    setLmp(addDays(new Date(), -(w * 7 + d)), true);
  });

  // --- trascinamento (mouse + touch)
  function startDrag(getPoint, moveEvt, endEvt) {
    return (e) => {
      if (e.type === "mousedown" && e.button !== 0) return;
      const rect = wheel.getBoundingClientRect();
      const cx = rect.left + rect.width / 2;
      const cy = rect.top + rect.height / 2;
      const angle = (ev) => {
        const p = getPoint(ev);
        return (Math.atan2(p.clientY - cy, p.clientX - cx) * 180) / Math.PI;
      };
      let last = angle(e);
      const onMove = (ev) => {
        if (ev.cancelable) ev.preventDefault();
        const a = angle(ev);
        let diff = a - last;
        if (diff > 180) diff -= 360;
        if (diff < -180) diff += 360;
        last = a;
        rotateBy(diff);
      };
      const onEnd = () => {
        document.removeEventListener(moveEvt, onMove);
        document.removeEventListener(endEvt, onEnd);
      };
      document.addEventListener(moveEvt, onMove, { passive: false });
      document.addEventListener(endEvt, onEnd);
    };
  }
  wheel.addEventListener("mousedown", startDrag((ev) => ev, "mousemove", "mouseup"));
  wheel.addEventListener("touchstart", startDrag((ev) => ev.touches[0] || ev.changedTouches[0], "touchmove", "touchend"), { passive: true });

  applyRotation(false);
  render();
})();
