from __future__ import annotations

import html
import json
from datetime import datetime
from pathlib import Path


TRANSFORM_ITEMS = [
    {
        "prompt": "1. (Ja — kobieta) Przez ostatni miesiąc intensywnie __________ (pracować — proces) nad raportem, ale wczoraj w końcu go __________ (skończyć — efekt).",
        "answers": ["pracowałam skończyłam", "pracowalam skonczylam"],
        "hint": "Сначала длительный процесс (pracowałam), затем завершённый результат (skończyłam).",
    },
    {
        "prompt": "2. (My — grupa mieszana) W zeszłym roku __________ (zmieniać / zmienić — decyzja) strategię, ponieważ rynek bardzo szybko się __________ (zmieniać — proces).",
        "answers": ["zmieniliśmy zmieniał", "zmienilismy zmienial"],
        "hint": "Однократное решение команды → zmieniliśmy; параллельный процесс на рынке → zmieniał.",
    },
    {
        "prompt": "3. (Oni) Kiedy __________ (wyjeżdżać / wyjechać) w trasę, nagle __________ (psuć się / zepsuć się) nawigacja.",
        "answers": ["wyjechali zepsuła się", "wyjechali zepsula sie"],
        "hint": "Выезд как отправное действие (wyjechali) и внезапная поломка навигации (zepsuła się, ona — nawigacja).",
    },
    {
        "prompt": "4. (Ja — mężczyzna) Od razu __________ (widzieć), że __________ (mieć) rację co do terminu.",
        "answers": [
            "widziałem miałeś",
            "widziałem miałem",
            "widziałem miałaś",
            "widzialem miales",
            "widzialem mialem",
            "widzialem mialas",
        ],
        "hint": "Чередование e → a перед -ł-: widziałem, а далее нужная форма глагола mieć (miałem / miałeś / miałaś).",
    },
    {
        "prompt": "5. (One) Dziewczyny długo __________ (rozmawiać) o wypaleniu zawodowym i w końcu __________ (postanowić) zrobić przerwę.",
        "answers": ["rozmawiały postanowiły", "rozmawialy postanowily"],
        "hint": "Род niemęskoosobowy (dziewczyny / one) → końcówki -ły (rozmawiały, postanowiły).",
    },
    {
        "prompt": "6. (Ty — do kobiety) Dlaczego nie __________ (odpisywać / odpisać) na wiadomość, skoro __________ (wiedzieć), że termin mija wieczorem?",
        "answers": ["odpisałaś wiedziałaś", "odpisalas wiedzialas"],
        "hint": "2-е лицо ед. ч., род женский → -łaś (odpisałaś, wiedziałaś).",
    },
]

DND_SENTENCES = [
    {
        "id": "dnd1",
        "before": "W zeszłym tygodniu zespół ",
        "after": " spotkanie z powodu awarii systemu.",
        "options": ["przełożył", "przekładał", "przełożyli", "przełożyły"],
        "answers": ["przełożył"],
        "hint": "Подлежащее 'zespół' (on, r. męski, liczba pojedyncza) + конкретный результат → przełożył.",
    },
    {
        "id": "dnd2",
        "before": "Kiedy mieszkaliśmy w nowym mieście, na początku często ",
        "after": " w nieznane miejsca.",
        "options": ["chodziliśmy", "poszliśmy", "chodziłyśmy", "przyszliśmy"],
        "answers": ["chodziliśmy"],
        "hint": "Повторяющееся действие в прошлом ('często') + группа с участием мужчины ('mieszkaliśmy') → chodziliśmy.",
    },
    {
        "id": "dnd3",
        "before": "Nikt nie ",
        "after": ", że projekt zmieni kierunek tak nagle.",
        "options": ["przewidział", "przewidziała", "przewidzieli", "przewidziałem"],
        "answers": ["przewidział"],
        "hint": "За местоимением 'nikt' согласование в мужском роде ед. числа → przewidział.",
    },
    {
        "id": "dnd4",
        "before": "Po kilku miesiącach pracy zdalnej wiele osób ",
        "after": ", że brakuje im żywego kontaktu.",
        "options": ["zauważyło", "zauważył", "zauważyli", "zauważyły"],
        "answers": ["zauważyło"],
        "hint": "Форма на -ło как обобщённое согласование с 'wiele osób' → zauważyło.",
    },
]

B2_EXAM_ITEMS = [
    {
        "prompt": "1. [B2 Transformacja — przyczyna i skutek] Ponieważ za późno __________ (zaczynać / zacząć) przygotowania, zabrakło nam czasu na dopracowanie szczegółów.",
        "answers": [
            "zaczęliśmy",
            "zaczęłyśmy",
            "zaczęłam",
            "zaczęłem",
            "zaczeliśmy",
            "zaczelysmy",
            "zaczelam",
            "zaczelem",
        ],
        "hint": "Укажите форму глагола 'zacząć' в прошедшем времени (во множественном числе и при окончаниях ą → ę: zaczęliśmy / zaczęłyśmy).",
    },
    {
        "prompt": "2. [B2 Kontekst opinii] Eksperci podkreślali, że w ubiegłym roku rynek pracy __________ (przechodzić / przejść — proces) wyraźną transformację.",
        "answers": ["przechodził", "przechodzil"],
        "hint": "Длительный процесс в течение прошлого года ('w ubiegłym roku... wyraźną transformację') → przechodził.",
    },
    {
        "prompt": "3. [B2 Pułapka aspektu] Wczoraj wreszcie __________ (znajdować / znaleźć) rozwiązanie problemu, z którym __________ (zmagać się — długo) od poniedziałku.",
        "answers": [
            "znalazłem zmagałem się",
            "znalazłam zmagałam się",
            "znalazł zmagał się",
            "znalazła zmagała się",
            "znaleźliśmy zmagaliśmy się",
            "znalazłyśmy zmagałyśmy się",
            "znalazlem zmagalem sie",
            "znalazlam zmagalam sie",
        ],
        "hint": "Сначала успешный итог ('wreszcie znalazłem/znalazłam/znaleźliśmy'), затем длительная работа над проблемой ('zmagałem/zmagałam/zmagaliśmy się').",
    },
    {
        "prompt": "4. [B2 Styl bardziej formalny / bezosobowy] W raporcie zaznaczono, że decyzję o zmianie harmonogramu __________ (podjąć — forma na -no/-to).",
        "answers": ["podjęto", "podjeto"],
        "hint": "Безличная форма прошедшего времени на -to от 'podjąć' → podjęto.",
    },
]

TEXT_CLOZE_ITEMS = [
    {
        "prompt": "Luka [1]: Na początku jesieni Marta i Tomek __________ (planować — proces) krótki wyjazd służbowo-wypoczynkowy.",
        "answers": ["planowali"],
        "hint": "Длительное намерение/процесс ('na początku jesieni...'), группа Marta i Tomek (męskoosobowy) → planowali.",
    },
    {
        "prompt": "Luka [2]: Przez dwa tygodnie dokładnie __________ (przygotowywać — proces) prezentację i omawiali harmonogram rozmów.",
        "answers": ["przygotowywali"],
        "hint": "Регулярная подготовка в течение двух недель ('przez dwa tygodnie...'), они → przygotowywali.",
    },
    {
        "prompt": "Luka [3]: Jednak w przeddzień wyjazdu pociąg __________ (mieć) awarię i Marta musiała szybko zmienić bilet.",
        "answers": ["miał", "mial"],
        "hint": "Подлежащее 'pociąg' (on, r. męski, liczba pojedyncza), чередование e → a → miał.",
    },
    {
        "prompt": "Luka [4]: Wtedy Marta __________ (dzwonić — efekt/czynność) do klienta i uprzedziła o małym opóźnieniu.",
        "answers": ["zadzwoniła", "zadzwonila"],
        "hint": "Конкретное действие в нужный момент ('wtedy... i uprzedziła'), она ('Marta') → zadzwoniła.",
    },
    {
        "prompt": "Luka [5]: Tomek w tym czasie __________ (sprawdzać — proces) dokumenty w hotelu i dopinał ostatnie szczegóły.",
        "answers": ["sprawdzał", "sprawdzal"],
        "hint": "Параллельный длительный процесс ('w tym czasie...'), он ('Tomek') → sprawdzał.",
    },
    {
        "prompt": "Luka [6]: Wieczorem oboje __________ (spotkać się — efekt) na kolacji i podsumowali pierwszy dzień.",
        "answers": ["spotkali się", "spotkali sie"],
        "hint": "Завершённое действие вечером ('wieczorem...'), oboje → spotkali się.",
    },
    {
        "prompt": "Luka [7]: Koleżanki z zespołu również __________ (śledzić — proces) postępy projektu i wysłały wsparcie.",
        "answers": ["śledziły", "sledzily"],
        "hint": "Подлежащее 'koleżanki' (one, niemęskoosobowy) → śledziły.",
    },
    {
        "prompt": "Luka [8]: Choć początek był nerwowy, ostatecznie cały wyjazd __________ (udać się — efekt) świetnie.",
        "answers": ["udał się", "udal sie"],
        "hint": "Подлежащее 'wyjazd' (on, r. męski, liczba pojedyncza), удачный итог → udał się.",
    },
]

TRUE_FALSE_ITEMS = [
    {
        "statement": "1. Marta i Tomek przygotowywali się do wyjazdu przez dwa tygodnie.",
        "correct": "Prawda",
        "hint": "В тексте прямо сказано: 'Przez dwa tygodnie dokładnie przygotowywali prezentację...'.",
    },
    {
        "statement": "2. Awaria pociągu wydarzyła się dopiero po zakończeniu całego wyjazdu.",
        "correct": "Fałsz",
        "hint": "Неверно: поломка поезда случилась накануне поездки ('w przeddzień wyjazdu pociąg miał awarię').",
    },
    {
        "statement": "3. Marta skontaktowała się z klientem i poinformowała o opóźnieniu.",
        "correct": "Prawda",
        "hint": "Да: она позвонила клиенту и предупредила о задержке ('zadzwoniła do klienta i uprzedziła o małym opóźnieniu').",
    },
    {
        "statement": "4. Wyjazd zakończył się niepowodzeniem i nikt nikomu nie pomógł.",
        "correct": "Fałsz",
        "hint": "Неверно: в итоге поездка прошла отлично ('ostatecznie cały wyjazd udał się świetnie').",
    },
]

TEXT_QUESTIONS = [
    {
        "prompt": "1. Co pokrzyżowało pierwotne plany w przeddzień wyjazdu?",
        "answers": ["awaria", "pociąg", "pociągu", "awarię", "pociag", "pociagu", "awarie"],
        "hint": "Вспомните, что произошло с транспортом за день до поездки ('pociąg miał awarię').",
    },
    {
        "prompt": "2. Czym zajmował się Tomek, kiedy Marta dzwoniła do klienta?",
        "answers": ["dokumenty", "dokumentów", "sprawdzał", "szczegóły", "w hotelu", "dokumentow", "sprawdzal", "szczegoly"],
        "hint": "Он проверял бумаги в отеле и дорабатывал детали ('sprawdzał dokumenty w hotelu...').",
    },
    {
        "prompt": "3. Jak ostatecznie oceniono ten wyjazd?",
        "answers": ["udał się", "udał", "świetnie", "dobrze", "udal sie", "udal", "swietnie"],
        "hint": "Итоговая оценка в конце абзаца: 'ostatecznie cały wyjazd udał się świetnie'.",
    },
]

DISCUSSION_TOPICS = [
    "1. Praca zdalna i hybrydowa: co w zeszłym roku pomagało Ci utrzymać koncentrację, a co utrudniało pracę?",
    "2. Zmiana planów w ostatniej chwili: opowiedz o sytuacji, gdy musiałaś/musiałeś szybko zmienić decyzję lub harmonogram.",
    "3. Przeciążenie i regeneracja: kiedy ostatnio poczułaś/poczułeś, że potrzebujesz przerwy — i co wtedy zrobiłaś/zrobiłeś?",
    "4. Nowe nawyki i adaptacja: co na początku wydawało się trudne, ale z czasem stało się naturalne?",
]

DEC_NOTES = [
    ("Przegląd ą → ę w odmianie czasu przeszłego", "W liczbie mnogiej i w formach z końcówkami osobowymi w wielu czasownikach pojawia się <em>ę</em>: <em>zaczęliśmy, zaczęłyśmy, podjęto</em> (przy <em>on zaczął</em>)."),
    ("Aspekt w narracji na poziomie B2", "Na B2 liczy się nie tylko poprawna końcówka, ale też precyzja aspektu: tło i proces budują dynamikę opowieści, a czasowniki dokonane wyznaczają punkty zwrotne i wnioski."),
    ("Spójność i słownictwo do dyskusji", "Warto łączyć zdania przeszłe z leksyką: <em>odłożyć na później, wypracować nawyk, wyjść z impasu, wyciągnąć wnioski, zmienić priorytety</em>."),
]

CSS_BLOCK = """
    :root {
      --bg: #f4f6f9;
      --card: #ffffff;
      --text: #161d26;
      --muted: #525d6d;
      --border: #dde3ec;
      --accent: #1d4ed8;
      --accent-bg: #e8efff;
      --ok-bg: #eaf7ee;
      --ok-bd: #2e8540;
      --err-bg: #fdecec;
      --err-bd: #c62828;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: Inter, Segoe UI, Arial, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.55;
    }
    .wrap { max-width: 940px; margin: 24px auto 92px; padding: 0 16px; }
    .hero, .stage {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 22px 24px;
      margin-bottom: 14px;
    }
    h1 { margin: 0 0 8px; font-size: 1.55rem; }
    h2 { margin: 0 0 10px; font-size: 1.18rem; color: var(--accent); }
    h3 { margin: 0 0 8px; font-size: 1rem; }
    .meta-line { display: flex; flex-wrap: wrap; gap: 8px; font-size: 0.88rem; color: var(--muted); margin-bottom: 12px; }
    .pill { background: var(--accent-bg); color: var(--accent); font-weight: 700; padding: 3px 10px; border-radius: 999px; }
    .top-btns { display: flex; flex-wrap: wrap; gap: 8px; }
    blockquote {
      margin: 12px 0;
      padding: 14px 18px;
      border-left: 4px solid var(--accent);
      background: #f8faff;
      border-radius: 0 8px 8px 0;
      font-size: 0.98rem;
    }
    .q-card { border: 1px solid var(--border); border-radius: 10px; padding: 14px 16px; margin-bottom: 10px; background: #fff; }
    .q-card.ok { background: var(--ok-bg); border-color: var(--ok-bd); }
    .q-card.err { background: var(--err-bg); border-color: var(--err-bd); }
    .q-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; }
    .q-label { font-size: 0.8rem; font-weight: 700; color: var(--muted); }
    .q-status { font-size: 0.88rem; font-weight: 700; }
    .q-prompt { font-weight: 500; margin-bottom: 8px; }
    .q-row { display: flex; flex-wrap: wrap; gap: 8px; }
    input[type="text"] { flex: 1 1 260px; padding: 8px 12px; border: 1px solid #c4cdd8; border-radius: 8px; font-size: 0.95rem; }
    button { border: none; border-radius: 8px; padding: 8px 14px; font-size: 0.88rem; font-weight: 600; cursor: pointer; }
    .btn-primary { background: var(--accent); color: #fff; }
    .btn-soft { background: #e8edf4; color: var(--text); }
    .btn-dark { background: #161d26; color: #fff; }
    .tf-btn.selected { background: var(--accent); color: #fff; }
    .auto-hint {
      display: none;
      margin-top: 8px;
      padding: 8px 12px;
      border-radius: 8px;
      background: rgba(198, 40, 40, 0.08);
      border-left: 3px solid var(--err-bd);
      color: #7f1d1d;
      font-size: 0.88rem;
    }
    .auto-hint.visible { display: block; }
    .q-meta { display: none; margin-top: 8px; padding-top: 8px; border-top: 1px dashed rgba(0, 0, 0, 0.14); font-size: 0.86rem; color: var(--muted); }
    body.show-keys .q-meta { display: block; }
    .dnd-sentence { font-size: 1rem; margin-bottom: 10px; }
    .drop-slot {
      display: inline-block;
      min-width: 110px;
      padding: 2px 10px;
      margin: 0 4px;
      border: 2px dashed var(--accent);
      border-radius: 8px;
      background: #f8faff;
      color: var(--accent);
      font-weight: 700;
      text-align: center;
    }
    .chip-bank { display: flex; flex-wrap: wrap; gap: 8px; }
    .drag-chip {
      background: #eef2f7;
      border: 1px solid #cbd5e1;
      border-radius: 999px;
      padding: 5px 12px;
      font-size: 0.88rem;
      font-weight: 600;
      cursor: grab;
      user-select: none;
    }
    .drag-chip.active { background: var(--accent); color: #fff; border-color: var(--accent); }
    .topics-list { margin: 8px 0 14px; padding-left: 20px; }
    .topics-list li { margin-bottom: 6px; }
    textarea { width: 100%; min-height: 110px; padding: 10px 12px; border: 1px solid #c4cdd8; border-radius: 8px; font-family: inherit; font-size: 0.95rem; }
    .pic-actions { display: flex; flex-wrap: wrap; align-items: center; gap: 10px; margin-top: 8px; }
    .check-note { font-size: 0.88rem; color: var(--muted); }
    .sticky-bar {
      position: fixed; left: 0; right: 0; bottom: 0;
      background: #161d26; color: #fff; padding: 12px 16px;
      display: flex; justify-content: center; z-index: 20;
    }
    .sticky-inner { width: 100%; max-width: 940px; display: flex; justify-content: space-between; align-items: center; gap: 10px; }
"""

JS_BLOCK = """
    const DATA = __DATA_JSON__;
    const STORAGE_KEY = "czas_przeszly_b2_lesson_clean_v2";
    const dndState = DATA.dnd.map(() => "");
    const tfState = DATA.tf.map(() => "");

    function norm(s) {
      return (s || "")
        .toLowerCase()
        .replace(/[.,!?;:()„”"']/g, " ")
        .replace(/\\s+/g, " ")
        .trim();
    }

    function showAutoHint(qid, isOk, hintText) {
      const box = document.getElementById("auto_hint_" + qid);
      if (!box) return;
      if (isOk) {
        box.classList.remove("visible");
        box.textContent = "";
      } else {
        box.classList.add("visible");
        box.innerHTML = "<strong>Podpowiedź przy błędzie:</strong> " + hintText;
      }
    }

    function isTextAnswerOk(item, rawInput) {
      const val = norm(rawInput);
      if (!val) return false;
      const allowed = (item.answers || []).map(norm);
      if (allowed.includes(val)) return true;
      return allowed.some((ans) => ans.length >= 4 && val.includes(ans));
    }

    function checkInputItem(group, idx) {
      const item = DATA[group][idx];
      const qid = group + "_" + idx;
      const inp = document.getElementById("in_" + qid);
      const card = document.getElementById("card_" + qid);
      const st = document.getElementById("st_" + qid);
      const ok = isTextAnswerOk(item, inp.value);

      card.classList.remove("ok", "err");
      if (ok) {
        card.classList.add("ok");
        st.textContent = "✓ Dobrze";
        st.style.color = "#1e6b30";
      } else {
        card.classList.add("err");
        st.textContent = "✕ Błąd";
        st.style.color = "#b71c1c";
      }
      showAutoHint(qid, ok, item.hint);
      saveAll();
      updateScore();
    }

    function pickChip(idx, val) {
      setDndValue(idx, val);
    }

    function setDndValue(idx, val) {
      dndState[idx] = val;
      const slot = document.getElementById("slot_dnd_" + idx);
      slot.textContent = val || "___";
      const bank = document.getElementById("bank_dnd_" + idx);
      bank.querySelectorAll(".drag-chip").forEach((el) => {
        el.classList.toggle("active", el.dataset.val === val);
      });
      saveAll();
    }

    function clearDnd(idx) {
      setDndValue(idx, "");
      document.getElementById("card_dnd_" + idx).classList.remove("ok", "err");
      document.getElementById("st_dnd_" + idx).textContent = "";
      showAutoHint("dnd_" + idx, true, "");
      updateScore();
    }

    function checkDnd(idx) {
      const item = DATA.dnd[idx];
      const val = norm(dndState[idx]);
      const card = document.getElementById("card_dnd_" + idx);
      const st = document.getElementById("st_dnd_" + idx);
      const ok = val.length > 0 && item.answers.map(norm).includes(val);

      card.classList.remove("ok", "err");
      if (ok) {
        card.classList.add("ok");
        st.textContent = "✓ Dobrze";
        st.style.color = "#1e6b30";
      } else {
        card.classList.add("err");
        st.textContent = "✕ Błąd";
        st.style.color = "#b71c1c";
      }
      showAutoHint("dnd_" + idx, ok, item.hint);
      saveAll();
      updateScore();
    }

    function selectTf(idx, choice) {
      tfState[idx] = choice;
      ["Prawda", "Fałsz"].forEach((opt) => {
        const btn = document.getElementById("btn_tf_" + idx + "_" + opt);
        if (btn) btn.classList.toggle("selected", opt === choice);
      });
      saveAll();
    }

    function checkTf(idx) {
      const item = DATA.tf[idx];
      const chosen = tfState[idx];
      const card = document.getElementById("card_tf_" + idx);
      const st = document.getElementById("st_tf_" + idx);
      const ok = chosen === item.correct;

      card.classList.remove("ok", "err");
      if (ok) {
        card.classList.add("ok");
        st.textContent = "✓ Dobrze";
        st.style.color = "#1e6b30";
      } else {
        card.classList.add("err");
        st.textContent = "✕ Błąd";
        st.style.color = "#b71c1c";
      }
      showAutoHint("tf_" + idx, ok, item.hint);
      saveAll();
      updateScore();
    }

    function checkAll() {
      ["transform", "cloze", "tq", "b2"].forEach((grp) => {
        DATA[grp].forEach((_, i) => checkInputItem(grp, i));
      });
      DATA.dnd.forEach((_, i) => checkDnd(i));
      DATA.tf.forEach((_, i) => checkTf(i));
    }

    function updateScore() {
      let ok = 0;
      let total = 0;
      ["transform", "cloze", "tq", "b2"].forEach((grp) => {
        DATA[grp].forEach((it, i) => {
          total += 1;
          if (isTextAnswerOk(it, document.getElementById("in_" + grp + "_" + i).value)) ok += 1;
        });
      });
      DATA.dnd.forEach((it, i) => {
        total += 1;
        if (norm(dndState[i]).length > 0 && it.answers.map(norm).includes(norm(dndState[i]))) ok += 1;
      });
      DATA.tf.forEach((it, i) => {
        total += 1;
        if (tfState[i] === it.correct) ok += 1;
      });
      document.getElementById("scoreBox").textContent = "Wynik: " + ok + " / " + total;
    }

    function checkEssay() {
      const raw = document.getElementById("txt_essay").value || "";
      const words = norm(raw).split(" ").filter(Boolean);
      const pastForms = words.filter((w) =>
        /(łem|łam|łeś|łaś|liśmy|łyśmy|liście|łyście|ono|ano|eno|li|ły)$/.test(w) && w.length >= 4
      );
      const sentences = raw.split(/[.!?]+/).map((s) => s.trim()).filter(Boolean).length;
      document.getElementById("fb_essay").textContent = pastForms.length
        ? "Formy przeszłe (" + pastForms.length + "): " + pastForms.join(", ") + " • Zdań: " + sentences
        : "Nie wykryto jeszcze wyraźnych form czasu przeszłego. Zdań: " + sentences;
      saveAll();
    }

    function toggleKeys() {
      document.body.classList.toggle("show-keys");
    }

    function saveAll() {
      const state = {
        transform: DATA.transform.map((_, i) => document.getElementById("in_transform_" + i).value),
        dnd: [...dndState],
        cloze: DATA.cloze.map((_, i) => document.getElementById("in_cloze_" + i).value),
        tf: [...tfState],
        tq: DATA.tq.map((_, i) => document.getElementById("in_tq_" + i).value),
        b2: DATA.b2.map((_, i) => document.getElementById("in_b2_" + i).value),
        essay: document.getElementById("txt_essay").value,
      };
      try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch (e) {}
    }

    function loadAll() {
      try {
        const raw = localStorage.getItem(STORAGE_KEY);
        if (!raw) return;
        const st = JSON.parse(raw);
        ["transform", "cloze", "tq", "b2"].forEach((grp) => {
          (st[grp] || []).forEach((v, i) => {
            const el = document.getElementById("in_" + grp + "_" + i);
            if (el) el.value = v;
          });
        });
        (st.dnd || []).forEach((v, i) => { if (v) setDndValue(i, v); });
        (st.tf || []).forEach((v, i) => { if (v) selectTf(i, v); });
        if (st.essay) document.getElementById("txt_essay").value = st.essay;
      } catch (e) {}
    }

    function resetAll() {
      ["transform", "cloze", "tq", "b2"].forEach((grp) => {
        DATA[grp].forEach((_, i) => {
          document.getElementById("in_" + grp + "_" + i).value = "";
          document.getElementById("st_" + grp + "_" + i).textContent = "";
          document.getElementById("card_" + grp + "_" + i).classList.remove("ok", "err");
          showAutoHint(grp + "_" + i, true, "");
        });
      });
      DATA.dnd.forEach((_, i) => clearDnd(i));
      DATA.tf.forEach((_, i) => {
        tfState[i] = "";
        ["Prawda", "Fałsz"].forEach((opt) => {
          const btn = document.getElementById("btn_tf_" + i + "_" + opt);
          if (btn) btn.classList.remove("selected");
        });
        document.getElementById("st_tf_" + i).textContent = "";
        document.getElementById("card_tf_" + i).classList.remove("ok", "err");
        showAutoHint("tf_" + i, true, "");
      });
      document.getElementById("txt_essay").value = "";
      document.getElementById("fb_essay").textContent = "";
      saveAll();
      updateScore();
    }

    document.querySelectorAll(".drag-chip").forEach((chip) => {
      const idx = Number(chip.dataset.dnd);
      const val = chip.dataset.val || "";
      chip.addEventListener("click", () => pickChip(idx, val));
      chip.addEventListener("dragstart", (e) => {
        e.dataTransfer.setData("text/plain", val);
      });
    });

    document.querySelectorAll(".drop-slot").forEach((slot) => {
      const idx = Number(slot.dataset.dnd);
      slot.addEventListener("dragover", (e) => e.preventDefault());
      slot.addEventListener("drop", (e) => {
        e.preventDefault();
        const val = e.dataTransfer.getData("text/plain");
        if (val) setDndValue(idx, val);
      });
    });

    ["transform", "cloze", "tq", "b2"].forEach((grp) => {
      DATA[grp].forEach((_, i) => {
        const el = document.getElementById("in_" + grp + "_" + i);
        el.addEventListener("input", saveAll);
        el.addEventListener("keydown", (e) => { if (e.key === "Enter") checkInputItem(grp, i); });
      });
    });
    document.getElementById("txt_essay").addEventListener("input", saveAll);

    loadAll();
    updateScore();
"""

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="pl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Lekcja interaktywna (A2+ / B1 → B2): Czas przeszły</title>
  <style>__CSS_HERE__</style>
</head>
<body>
  <div class="wrap">
    <div class="hero">
      <h1>Czas przeszły: formy, aspekt, długi tekst, dyskusja i format B2</h1>
      <div class="meta-line">
        <span class="pill">A2+ / B1 → B2</span>
        <span>Podpowiedzi przy błędzie • Drag &amp; Drop • Tekst (~150 słów) + Prawda/Fałsz • B2</span>
        <span>Wygenerowano: __NOW_STR__</span>
      </div>
      <div class="top-btns">
        <button type="button" class="btn-soft" onclick="toggleKeys()">Pokaż / ukryj klucze</button>
        <button type="button" class="btn-soft" onclick="resetAll()">Wyczyść wszystko</button>
      </div>
    </div>

    <section class="stage">
      <h2>1. Wstawianie form z podpowiedzią czasownika</h2>
      <p>Zmień podane czasowniki na właściwą formę czasu przeszłego. Przy błędnej odpowiedzi od razu pojawi się podpowiedź.</p>
      __TRANSFORM_CARDS__
    </section>

    <section class="stage">
      <h2>2. Przeciąganie (Drag &amp; Drop) do zdań w kontekście</h2>
      <p>Przeciągnij właściwą formę do luki albo kliknij wybraną formę, aby wstawić ją w zdanie.</p>
      __DND_CARDS__
    </section>

    <section class="stage">
      <h2>3. Długi tekst z lukami (~150 słów) + Prawda / Fałsz + Pytania</h2>
      <blockquote>
        „Na początku jesieni Marta i Tomek <strong>[1]</strong> krótki wyjazd służbowo-wypoczynkowy do innego miasta. Przez dwa tygodnie dokładnie <strong>[2]</strong> prezentację, omawiali harmonogram rozmów oraz ustalali podział zadań przed spotkaniem z partnerami. Jednak w przeddzień wyjazdu pociąg <strong>[3]</strong> awarię i Marta musiała szybko zmienić bilet na późniejsze połączenie. Wtedy Marta <strong>[4]</strong> do klienta i uprzedziła o małym opóźnieniu, żeby uniknąć nieporozumień. Tomek w tym czasie <strong>[5]</strong> dokumenty w hotelu i dopinał ostatnie szczegóły przed poranną naradą. Wieczorem oboje <strong>[6]</strong> na kolacji w centrum i spokojnie podsumowali pierwszy dzień pracy. Koleżanki z zespołu również <strong>[7]</strong> postępy projektu i wysłały im krótką wiadomość ze wsparciem na kolejne spotkania. Choć początek był nerwowy i wymagał szybkich decyzji, ostatecznie cały wyjazd <strong>[8]</strong> świetnie, a zespół wyciągnął praktyczne wnioski na przyszłość.”
      </blockquote>
      <h3>3A. Uzupełnij luki [1]–[8] w czasie przeszłym</h3>
      __CLOZE_CARDS__
      <h3>3B. Prawda czy Fałsz?</h3>
      __TF_CARDS__
      <h3>3C. Pytania otwarte / krótkie odpowiedzi na podstawie tekstu</h3>
      __TQ_CARDS__
    </section>

    <section class="stage">
      <h2>4. Moduł egzaminacyjny (poziom B2)</h2>
      <p>Transformacje, niuanse aspektu oraz formy bezosobowe w bardziej wymagającym kontekście.</p>
      __B2_CARDS__
    </section>

    <section class="stage">
      <h2>5. Aktualne tematy do dyskusji i krótka wypowiedź (mówienie / pisanie)</h2>
      <p>Wybierz jeden lub dwa tematy i przygotuj wypowiedź w czasie przeszłym (5–7 zdań):</p>
      <ul class="topics-list">
        __TOPICS_HTML__
      </ul>
      <textarea id="txt_essay" placeholder="Napisz swoją wypowiedź lub notatki do rozmowy w czasie przeszłym..."></textarea>
      <div class="pic-actions">
        <button type="button" class="btn-soft" onclick="checkEssay()">Sprawdź formy przeszłe w wypowiedzi</button>
        <span class="check-note" id="fb_essay"></span>
      </div>
      <h3 style="margin-top:16px;">Komentarz metodyczny / DEC</h3>
      <ul>
        __DEC_HTML__
      </ul>
    </section>
  </div>

  <div class="sticky-bar">
    <div class="sticky-inner">
      <strong id="scoreBox">Wynik: 0 / 0</strong>
      <button type="button" class="btn-primary" onclick="checkAll()">Sprawdź wszystkie</button>
    </div>
  </div>

  <script>__JS_HERE__</script>
</body>
</html>
"""


def render_input_cards(items: list[dict], prefix: str, placeholder: str) -> str:
    out = []
    for idx, it in enumerate(items):
        qid = f"{prefix}_{idx}"
        out.append(
            f"""
            <div class="q-card" id="card_{qid}">
              <div class="q-top">
                <span class="q-label">Zadanie {idx + 1}</span>
                <span class="q-status" id="st_{qid}"></span>
              </div>
              <div class="q-prompt">{html.escape(it["prompt"])}</div>
              <div class="q-row">
                <input type="text" id="in_{qid}" placeholder="{html.escape(placeholder)}" autocomplete="off" />
                <button type="button" class="btn-dark" onclick="checkInputItem('{prefix}', {idx})">Sprawdź</button>
              </div>
              <div class="auto-hint" id="auto_hint_{qid}"></div>
              <div class="q-meta">
                <div><strong>Podpowiedź:</strong> {html.escape(it["hint"])}</div>
                <div><strong>Klucz:</strong> {html.escape(" / ".join(it["answers"][:3]))}</div>
              </div>
            </div>
            """
        )
    return "\n".join(out)


def render_dnd_cards() -> str:
    dnd_cards = []
    for idx, d in enumerate(DND_SENTENCES):
        chips = "\n".join(
            f'<span class="drag-chip" draggable="true" data-dnd="{idx}" data-val="{html.escape(opt, quote=True)}">{html.escape(opt)}</span>'
            for opt in d["options"]
        )
        dnd_cards.append(
            f"""
            <div class="q-card" id="card_dnd_{idx}">
              <div class="q-top">
                <span class="q-label">Przeciągnij lub kliknij słowo • {idx + 1}</span>
                <span class="q-status" id="st_dnd_{idx}"></span>
              </div>
              <div class="dnd-sentence">
                <span>{html.escape(d["before"])}</span>
                <span class="drop-slot" id="slot_dnd_{idx}" data-dnd="{idx}">___</span>
                <span>{html.escape(d["after"])}</span>
              </div>
              <div class="chip-bank" id="bank_dnd_{idx}">{chips}</div>
              <div class="q-row" style="margin-top:8px;">
                <button type="button" class="btn-dark" onclick="checkDnd({idx})">Sprawdź</button>
                <button type="button" class="btn-soft" onclick="clearDnd({idx})">Wyczyść</button>
              </div>
              <div class="auto-hint" id="auto_hint_dnd_{idx}"></div>
              <div class="q-meta">
                <div><strong>Podpowiedź:</strong> {html.escape(d["hint"])}</div>
                <div><strong>Klucz:</strong> {html.escape(" / ".join(d["answers"]))}</div>
              </div>
            </div>
            """
        )
    return "\n".join(dnd_cards)


def render_tf_cards() -> str:
    tf_cards = []
    for idx, item in enumerate(TRUE_FALSE_ITEMS):
        tf_cards.append(
            f"""
            <div class="q-card" id="card_tf_{idx}">
              <div class="q-top">
                <span class="q-label">Prawda / Fałsz • {idx + 1}</span>
                <span class="q-status" id="st_tf_{idx}"></span>
              </div>
              <div class="q-prompt">{html.escape(item["statement"])}</div>
              <div class="q-row">
                <button type="button" class="btn-soft tf-btn" id="btn_tf_{idx}_Prawda" onclick="selectTf({idx}, 'Prawda')">Prawda</button>
                <button type="button" class="btn-soft tf-btn" id="btn_tf_{idx}_Fałsz" onclick="selectTf({idx}, 'Fałsz')">Fałsz</button>
                <button type="button" class="btn-dark" onclick="checkTf({idx})">Sprawdź</button>
              </div>
              <div class="auto-hint" id="auto_hint_tf_{idx}"></div>
              <div class="q-meta">
                <div><strong>Podpowiedź:</strong> {html.escape(item["hint"])}</div>
                <div><strong>Klucz:</strong> {html.escape(item["correct"])}</div>
              </div>
            </div>
            """
        )
    return "\n".join(tf_cards)


def build_html() -> str:
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    payload = json.dumps(
        {
            "transform": TRANSFORM_ITEMS,
            "dnd": DND_SENTENCES,
            "b2": B2_EXAM_ITEMS,
            "cloze": TEXT_CLOZE_ITEMS,
            "tf": TRUE_FALSE_ITEMS,
            "tq": TEXT_QUESTIONS,
        },
        ensure_ascii=False,
    )
    js_code = JS_BLOCK.replace("__DATA_JSON__", payload)
    topics_html = "\n".join(f"<li>{html.escape(t)}</li>" for t in DISCUSSION_TOPICS)
    dec_html = "\n".join(
        f"<li><strong>{html.escape(title)}:</strong> {text}</li>" for title, text in DEC_NOTES
    )

    page = HTML_TEMPLATE
    replacements = {
        "__CSS_HERE__": CSS_BLOCK,
        "__JS_HERE__": js_code,
        "__NOW_STR__": html.escape(now_str),
        "__TRANSFORM_CARDS__": render_input_cards(
            TRANSFORM_ITEMS, "transform", "Wpisz formę (lub dwie formy przez spację)..."
        ),
        "__DND_CARDS__": render_dnd_cards(),
        "__CLOZE_CARDS__": render_input_cards(TEXT_CLOZE_ITEMS, "cloze", "Wpisz formę do luki..."),
        "__TF_CARDS__": render_tf_cards(),
        "__TQ_CARDS__": render_input_cards(TEXT_QUESTIONS, "tq", "Wpisz krótką odpowiedź po polsku..."),
        "__B2_CARDS__": render_input_cards(B2_EXAM_ITEMS, "b2", "Wpisz formę na poziomie B2..."),
        "__TOPICS_HTML__": topics_html,
        "__DEC_HTML__": dec_html,
    }
    for key, val in replacements.items():
        page = page.replace(key, val)
    return page


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    out_dir = base_dir / "generated_lessons"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "czas_przeszly_b2_lesson.html"
    out_file.write_text(build_html(), encoding="utf-8")
    print(f"Урок сохранён: {out_file}")


if __name__ == "__main__":
    main()