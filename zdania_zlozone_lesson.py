from __future__ import annotations

import html
import json
from datetime import datetime
from pathlib import Path


CONTROLLED_ITEMS = [
    {
        "prompt": "1. Uważam, __________ nauka regularna daje lepsze efekty niż zakuwanie przed egzaminem.",
        "answers": ["że"],
        "hint": "После глаголов мнения/передачи информации (uważać, myśleć, wiedzieć) обычно используется że.",
    },
    {
        "prompt": "2. Robię krótkie notatki podczas czytania, __________ łatwiej zapamiętać kluczowe pojęcia.",
        "answers": ["żeby", "aby"],
        "hint": "Цель действия («чтобы»): żeby / aby.",
    },
    {
        "prompt": "3. Zostałem dziś w domu, __________ na zewnątrz pada ulewny deszcz.",
        "answers": ["bo", "ponieważ"],
        "hint": "Причина («потому что»): bo / ponieważ.",
    },
    {
        "prompt": "4. __________ masz mało czasu w ciągu dnia, zaplanuj najważniejsze zadania rano.",
        "answers": ["jeśli", "jeżeli"],
        "hint": "Условие в начале предложения («если»): jeśli / jeżeli.",
    },
    {
        "prompt": "5. Zawsze sprawdzam argumenty w tekście, __________ piszę rozprawkę lub esej.",
        "answers": ["kiedy", "gdy"],
        "hint": "Временное значение («когда»): kiedy / gdy.",
    },
    {
        "prompt": "6. __________ wyślesz zgłoszenie dzisiaj, __________ zdążysz na pierwszy termin.",
        "answers": [
            "jeśli ... to",
            "jeśli... to",
            "jeśli, to",
            "jeśli to",
            "jeżeli ... to",
            "jeżeli... to",
            "jeżeli, to",
            "jeżeli to",
            "jeśli / to",
            "jeśli / ... / to",
        ],
        "hint": "Парная конструкция условия и следствия: jeśli ..., to ... (можно вписать целиком, например: jeśli ..., to).",
    },
    {
        "prompt": "7. Autor artykułu podkreśla, __________ elastyczny grafik zwiększa koncentrację zespołu.",
        "answers": ["że"],
        "hint": "Косвенная речь / утверждение после podkreślać: że.",
    },
    {
        "prompt": "8. Wybieram komunikację miejską zamiast samochodu, __________ uniknąć korków w centrum.",
        "answers": ["żeby", "aby"],
        "hint": "Цель («чтобы избежать»): żeby / aby.",
    },
    {
        "prompt": "9. __________ projekt wymagał dodatkowej analizy danych, oddaliśmy go dzień później.",
        "answers": ["ponieważ", "bo"],
        "hint": "Причина в более книжном/аргументированном стиле (часто в начале фразы): ponieważ.",
    },
    {
        "prompt": "10. __________ kończę pracę przy komputerze, robię krótki spacer na świeżym powietrzu.",
        "answers": ["kiedy", "gdy"],
        "hint": "Повторяющееся действие во времени: kiedy / gdy.",
    },
]

SEMI_CONTROLLED_ITEMS = [
    {
        "prompt": "1. W eseju warto jasno pokazać, __________ argument wynika z konkretnego przykładu.",
        "answers": ["jak", "dlaczego", "że", "w jaki sposób"],
        "hint": "Связка в рассуждении: jak / dlaczego / że.",
    },
    {
        "prompt": "2. Używamy spójników podrzędnych, __________ tekst był spójny i logiczny.",
        "answers": ["żeby", "aby"],
        "hint": "Цель («чтобы текст был связным»): żeby / aby.",
    },
    {
        "prompt": "3. Niektórzy studenci odkładają pisanie na ostatnią chwilę, __________ brakuje im jasnego planu.",
        "answers": ["bo", "ponieważ"],
        "hint": "Объяснение причины: bo / ponieważ.",
    },
    {
        "prompt": "4. __________ wprowadzisz prosty system powtórek, __________ szybciej zauważysz postępy.",
        "answers": [
            "jeśli ... to",
            "jeśli... to",
            "jeśli, to",
            "jeśli to",
            "jeżeli ... to",
            "jeżeli... to",
            "jeżeli, to",
            "jeżeli to",
        ],
        "hint": "Коррелят условия и результата: jeśli ..., to ...",
    },
    {
        "prompt": "5. __________ brakuje czasu na pełny odpoczynek, spada uwaga i rośnie zmęczenie.",
        "answers": ["kiedy", "gdy", "jeśli", "jeżeli"],
        "hint": "Временное или условное соотношение: kiedy / gdy / jeśli.",
    },
    {
        "prompt": "6. __________ czytelnik widzi konkretne dowody, łatwiej akceptuje tezę autora.",
        "answers": ["kiedy", "gdy", "jeśli", "jeżeli"],
        "hint": "Условие или регулярная ситуация: kiedy / gdy / jeśli.",
    },
]

PICTURE_TASKS = [
    {
        "id": "pic1",
        "title": "Картинка 1. Работа в кафе у окна и планирование дня",
        "svg": """
        <svg viewBox="0 0 420 190" width="100%" height="190" role="img" aria-label="Работа в кафе у окна">
          <rect x="0" y="0" width="420" height="190" rx="10" fill="#eef3f9"/>
          <rect x="24" y="22" width="130" height="92" rx="6" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/>
          <line x1="89" y1="22" x2="89" y2="114" stroke="#94a3b8" stroke-width="1.5"/>
          <line x1="24" y1="68" x2="154" y2="68" stroke="#94a3b8" stroke-width="1.5"/>
          <circle cx="126" cy="44" r="11" fill="#fbbf24"/>
          <rect x="180" y="118" width="210" height="14" rx="4" fill="#64748b"/>
          <rect x="215" y="76" width="90" height="42" rx="4" fill="#1e293b"/>
          <rect x="223" y="83" width="74" height="28" rx="2" fill="#93c5fd"/>
          <circle cx="342" cy="106" r="12" fill="#ffffff" stroke="#64748b" stroke-width="2"/>
          <path d="M354 102 Q363 102 363 108 Q363 114 354 114" fill="none" stroke="#64748b" stroke-width="2"/>
          <circle cx="260" cy="46" r="16" fill="#f59e0b"/>
          <path d="M236 118 Q236 74 260 74 Q284 74 284 118" fill="#1d4ed8"/>
          <text x="24" y="164" fill="#334155" font-size="13" font-family="Arial, sans-serif">Okno • słońce • laptop • kawa • notatki</text>
        </svg>
        """,
        "prompts": [
            "Opisz, co robi osoba na ilustracji i kiedy woli pracować w ten sposób (kiedy / gdy).",
            "Wyjaśnij, dlaczego taki wybór może być wygodny albo problematyczny (bo / ponieważ).",
            "Sformułuj warunek lub cel (żeby / jeśli... to).",
        ],
    },
    {
        "id": "pic2",
        "title": "Картинка 2. Дорога в город / выбор транспорта в час пик",
        "svg": """
        <svg viewBox="0 0 420 190" width="100%" height="190" role="img" aria-label="Выбор транспорта и дорога">
          <rect x="0" y="0" width="420" height="190" rx="10" fill="#f1f5f9"/>
          <path d="M0 132 L420 132 L420 190 L0 190 Z" fill="#334155"/>
          <line x1="15" y1="160" x2="405" y2="160" stroke="#f8fafc" stroke-width="3" stroke-dasharray="14 12"/>
          <rect x="52" y="96" width="96" height="36" rx="6" fill="#ef4444"/>
          <circle cx="76" cy="134" r="10" fill="#0f172a"/>
          <circle cx="124" cy="134" r="10" fill="#0f172a"/>
          <rect x="235" y="84" width="125" height="48" rx="7" fill="#2563eb"/>
          <rect x="248" y="93" width="24" height="16" rx="2" fill="#dbeafe"/>
          <rect x="280" y="93" width="24" height="16" rx="2" fill="#dbeafe"/>
          <rect x="312" y="93" width="24" height="16" rx="2" fill="#dbeafe"/>
          <circle cx="262" cy="134" r="10" fill="#0f172a"/>
          <circle cx="332" cy="134" r="10" fill="#0f172a"/>
          <text x="24" y="42" fill="#1e293b" font-size="13" font-weight="bold" font-family="Arial, sans-serif">Wybór środka transportu w godzinach szczytu</text>
          <text x="24" y="62" fill="#475569" font-size="12" font-family="Arial, sans-serif">Korki • punktualność • czas dojazdu • wygoda</text>
        </svg>
        """,
        "prompts": [
            "Porównaj sytuację na drodze: co dzieje się, kiedy na ulicach jest tłok (kiedy / jeśli).",
            "Napisz, jaki środek transportu wybierzesz i dlaczego (bo / ponieważ / żeby).",
            "Dodaj wniosek z konstrukcją „jeśli..., to...” o planowaniu czasu.",
        ],
    },
]

DEC_NOTES = [
    ("Запятая перед союзами", "В польском языке перед że, żeby, bo, ponieważ, kiedy, jeśli обычно ставится запятая: <em>Wiem, że...</em>, <em>Robię to, żeby...</em>, <em>Jeśli..., to...</em>."),
    ("żeby + bezokolicznik vs. że + czasownik", "Если субъект один («я хочу, чтобы я успел»), в польском часто естественнее инфинитив: <em>Chcę zdążyć</em> или <em>Wychodzę wcześniej, żeby zdążyć</em>, а <em>żeby</em> с личной формой глагола часто указывает на волю/цель в отношении другого лица или подчёркнутую цель."),
    ("bo vs. ponieważ", "<em>Bo</em> звучит живее и разговорнее, <em>ponieważ</em> чаще встречается в аргументированных текстах, эссе и официальной/учебной речи."),
    ("jeśli / jeżeli + to", "Вторая часть условного предложения часто усиливается словом <em>to</em>: <em>Jeśli zaczniesz wcześniej, to unikniesz stresu.</em>"),
]


def build_html() -> str:
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    payload = json.dumps(
        {"controlled": CONTROLLED_ITEMS, "semi": SEMI_CONTROLLED_ITEMS},
        ensure_ascii=False,
    )

    def render_rows(items: list[dict], prefix: str) -> str:
        out = []
        for idx, it in enumerate(items):
            qid = f"{prefix}_{idx}"
            out.append(
                f"""
                <div class="q-card" id="card_{qid}">
                  <div class="q-top">
                    <span class="q-label">Pytanie {idx + 1}</span>
                    <span class="q-status" id="st_{qid}"></span>
                  </div>
                  <div class="q-prompt">{html.escape(it["prompt"])}</div>
                  <div class="q-row">
                    <input type="text" id="in_{qid}" placeholder="Wpisz spójnik lub konstrukcję..." autocomplete="off" />
                    <button type="button" class="btn-dark" onclick="checkOne('{prefix}', {idx})">Sprawdź</button>
                  </div>
                  <div class="q-meta">
                    <div><strong>Podpowiedź:</strong> {html.escape(it["hint"])}</div>
                    <div><strong>Klucz:</strong> {html.escape(" / ".join(it["answers"][:3]))}</div>
                  </div>
                </div>
                """
            )
        return "\n".join(out)

    pic_blocks = []
    for p in PICTURE_TASKS:
        li_prompts = "\n".join(f"<li>{html.escape(line)}</li>" for line in p["prompts"])
        pic_blocks.append(
            f"""
            <div class="pic-card">
              <h3>{html.escape(p["title"])}</h3>
              <div class="svg-box">{p["svg"]}</div>
              <ul class="pic-prompts">{li_prompts}</ul>
              <textarea id="txt_{p["id"]}" placeholder="Napisz opis (4–6 zdań), używając: że, żeby, bo, ponieważ, kiedy, jeśli... to..."></textarea>
              <div class="pic-actions">
                <button type="button" class="btn-soft" onclick="analyzeText('{p["id"]}', 'fb_{p["id"]}')">Sprawdź spójniki w opisie</button>
                <span class="check-note" id="fb_{p["id"]}"></span>
              </div>
            </div>
            """
        )

    dec_html = "\n".join(
        f"<li><strong>{html.escape(title)}:</strong> {text}</li>" for title, text in DEC_NOTES
    )

    return f"""<!DOCTYPE html>
<html lang="pl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Lekcja interaktywna: Zdania złożone podrzędnie</title>
  <style>
    :root {{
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
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: Inter, Segoe UI, Arial, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.55;
    }}
    .wrap {{ max-width: 920px; margin: 24px auto 88px; padding: 0 16px; }}
    .hero, .stage {{
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 22px 24px;
      margin-bottom: 14px;
    }}
    h1 {{ margin: 0 0 8px; font-size: 1.55rem; }}
    h2 {{ margin: 0 0 10px; font-size: 1.18rem; color: var(--accent); }}
    h3 {{ margin: 0 0 10px; font-size: 1rem; }}
    .meta-line {{ display: flex; flex-wrap: wrap; gap: 8px; font-size: 0.88rem; color: var(--muted); margin-bottom: 12px; }}
    .pill {{ background: var(--accent-bg); color: var(--accent); font-weight: 700; padding: 3px 10px; border-radius: 999px; }}
    .top-btns {{ display: flex; flex-wrap: wrap; gap: 8px; }}
    blockquote {{
      margin: 12px 0;
      padding: 12px 16px;
      border-left: 4px solid var(--accent);
      background: #f8faff;
      border-radius: 0 8px 8px 0;
    }}
    .grid-2 {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 12px; }}
    .mini-box {{ border: 1px solid var(--border); border-radius: 10px; padding: 12px 14px; background: #fcfcfd; }}
    .q-card {{ border: 1px solid var(--border); border-radius: 10px; padding: 14px 16px; margin-bottom: 10px; background: #fff; }}
    .q-card.ok {{ background: var(--ok-bg); border-color: var(--ok-bd); }}
    .q-card.err {{ background: var(--err-bg); border-color: var(--err-bd); }}
    .q-top {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; }}
    .q-label {{ font-size: 0.8rem; font-weight: 700; color: var(--muted); }}
    .q-status {{ font-size: 0.88rem; font-weight: 700; }}
    .q-prompt {{ font-weight: 500; margin-bottom: 8px; }}
    .q-row {{ display: flex; flex-wrap: wrap; gap: 8px; }}
    input[type="text"] {{ flex: 1 1 240px; padding: 8px 12px; border: 1px solid #c4cdd8; border-radius: 8px; font-size: 0.95rem; }}
    button {{ border: none; border-radius: 8px; padding: 8px 14px; font-size: 0.88rem; font-weight: 600; cursor: pointer; }}
    .btn-primary {{ background: var(--accent); color: #fff; }}
    .btn-soft {{ background: #e8edf4; color: var(--text); }}
    .btn-dark {{ background: #161d26; color: #fff; }}
    .q-meta {{ display: none; margin-top: 8px; padding-top: 8px; border-top: 1px dashed rgba(0, 0, 0, 0.14); font-size: 0.86rem; color: var(--muted); }}
    body.show-keys .q-meta {{ display: block; }}
    .pic-card {{ border: 1px solid var(--border); border-radius: 12px; padding: 16px; margin-bottom: 14px; background: #fcfcfd; }}
    .svg-box {{ margin-bottom: 10px; }}
    .pic-prompts {{ margin: 0 0 10px; padding-left: 18px; color: var(--muted); font-size: 0.92rem; }}
    textarea {{ width: 100%; min-height: 105px; padding: 10px 12px; border: 1px solid #c4cdd8; border-radius: 8px; font-family: inherit; font-size: 0.95rem; }}
    .pic-actions {{ display: flex; flex-wrap: wrap; align-items: center; gap: 10px; margin-top: 8px; }}
    .check-note {{ font-size: 0.88rem; color: var(--muted); }}
    .sticky-bar {{
      position: fixed; left: 0; right: 0; bottom: 0;
      background: #161d26; color: #fff; padding: 12px 16px;
      display: flex; justify-content: center; z-index: 20;
    }}
    .sticky-inner {{ width: 100%; max-width: 920px; display: flex; justify-content: space-between; align-items: center; gap: 10px; }}
  </style>
</head>
<body>
  <div class="wrap">
    <div class="hero">
      <h1>Zdania złożone podrzędnie: że, żeby, bo, ponieważ, kiedy, jeśli / jeśli... to</h1>
      <div class="meta-line">
        <span class="pill">Spójność tekstu • Esej • Mowa</span>
        <span>CELTA Lesson + Obrazki + Autocheck</span>
        <span>Wygenerowano: {html.escape(now_str)}</span>
      </div>
      <div class="top-btns">
        <button type="button" class="btn-soft" onclick="toggleKeys()">Klucze i podpowiedzi</button>
        <button type="button" class="btn-soft" onclick="resetAll()">Wyczyść odpowiedzi</button>
      </div>
    </div>

    <section class="stage">
      <h2>Stage 1. Lead-in &amp; Context (tekst w kontekście)</h2>
      <p><strong>Lead-in:</strong> zastanów się, jak łączysz myśli w dłuższym wypowiedzeniu — kiedy podajesz przyczynę, cel, warunek albo czas.</p>
      <blockquote>
        „Wielu osobom wydaje się, <strong>że</strong> praca w domu zawsze oszczędza czas. To prawda, <strong>kiedy</strong> mamy jasny plan dnia i spokojne miejsce do nauki. Z drugiej strony, <strong>jeśli</strong> odkładamy zadania na wieczór, <strong>to</strong> łatwo tracimy koncentrację. Ja zazwyczaj robię najważniejsze rzeczy rano, <strong>ponieważ</strong> wtedy najłatwiej mi się skupić, a krótkie przerwy robię po to, <strong>żeby</strong> nie przemęczać wzroku. Czasem wracam do notatek po południu, <strong>bo</strong> chcę upewnić się, że niczego nie pominąłem.”
      </blockquote>
    </section>

    <section class="stage">
      <h2>Stage 2. Noticing &amp; MFP</h2>
      <p><strong>Noticing:</strong> znajdź w tekście przykłady użycia <em>że</em>, <em>kiedy</em>, <em>jeśli... to</em>, <em>ponieważ</em>, <em>żeby</em> i <em>bo</em>. Zwróć uwagę na przecinki oraz na to, jaką relację buduje każdy spójnik.</p>
      <div class="grid-2">
        <div class="mini-box">
          <h3>Treść i cel (że / żeby)</h3>
          <ul>
            <li><strong>że</strong> — wprowadza treść myśli, opinii lub informacji (<em>uważam, że...</em>).</li>
            <li><strong>żeby</strong> — wskazuje cel działania (<em>robię to, żeby...</em>).</li>
          </ul>
        </div>
        <div class="mini-box">
          <h3>Przyczyna, czas, warunek (bo / ponieważ / kiedy / jeśli... to)</h3>
          <ul>
            <li><strong>bo / ponieważ</strong> — przyczyna (<em>bo</em> — częściej potocznie/naturalnie, <em>ponieważ</em> — też w argumentacji).</li>
            <li><strong>kiedy</strong> — relacja czasowa; <strong>jeśli..., to...</strong> — warunek i konsekwencja.</li>
          </ul>
        </div>
      </div>
    </section>

    <section class="stage">
      <h2>Stage 3. Controlled Practice (wybór spójnika)</h2>
      {render_rows(CONTROLLED_ITEMS, "ctrl")}
    </section>

    <section class="stage">
      <h2>Stage 4. Semi-Controlled Practice (spójność i argumentacja)</h2>
      {render_rows(SEMI_CONTROLLED_ITEMS, "semi")}
    </section>

    <section class="stage">
      <h2>Stage 5. Opis ilustracji (obrazki + spójniki w praktyce)</h2>
      <p>Opisz każdą ilustrację w kilku zdaniach, łącząc myśli za pomocą spójników podrzędnych.</p>
      {"".join(pic_blocks)}
    </section>

    <section class="stage">
      <h2>Stage 6. Freer Practice &amp; Delayed Error Correction (DEC)</h2>
      <p><strong>Zadanie pisemne / mówienie:</strong> napisz krótki akapit (6–8 zdań) na temat: <em>„Jak planować naukę i pracę, aby zachować równowagę?”</em> — użyj co najmniej 4 różnych spójników z lekcji.</p>
      <textarea id="txt_free" placeholder="Twój akapit / notatki do wypowiedzi ustnej..."></textarea>
      <div class="pic-actions">
        <button type="button" class="btn-soft" onclick="analyzeText('txt_free', 'fb_free')">Sprawdź spójniki w akapicie</button>
        <span class="check-note" id="fb_free"></span>
      </div>
      <h3 style="margin-top:16px;">Wskazówki korekcyjne (DEC)</h3>
      <ul>
        {dec_html}
      </ul>
    </section>
  </div>

  <div class="sticky-bar">
    <div class="sticky-inner">
      <strong id="scoreBox">Testy: 0 / {len(CONTROLLED_ITEMS) + len(SEMI_CONTROLLED_ITEMS)}</strong>
      <button type="button" class="btn-primary" onclick="checkAll()">Sprawdź wszystkie testy</button>
    </div>
  </div>

  <script>
    const DATA = {payload};
    const STORAGE_KEY = "zdania_zlozone_lesson_v2";

    function norm(s) {{
      return (s || "")
        .toLowerCase()
        .replace(/\\s*\\.\\.\\.\\s*/g, " ")
        .replace(/[.,!?;:()„”"']/g, " ")
        .replace(/\\s+/g, " ")
        .trim();
    }}

    function isItemCorrect(item, rawInput) {{
      const val = norm(rawInput);
      if (!val) return false;
      const allowed = (item.answers || []).map(norm);
      if (allowed.includes(val)) return true;
      // Поддержка парных конструкций вроде "jeśli ... to" если ввели оба слова в нужном порядке
      if (allowed.some((a) => a.includes("jeśli") && a.includes("to")) && val.includes("jeśli") && val.includes("to")) {{
        return true;
      }}
      if (allowed.some((a) => a.includes("jeżeli") && a.includes("to")) && val.includes("jeżeli") && val.includes("to")) {{
        return true;
      }}
      return false;
    }}

    function checkOne(group, idx) {{
      const item = DATA[group][idx];
      const qid = `${{group}}_${{idx}}`;
      const inp = document.getElementById(`in_${{qid}}`);
      const card = document.getElementById(`card_${{qid}}`);
      const st = document.getElementById(`st_${{qid}}`);
      const ok = isItemCorrect(item, inp.value);

      card.classList.remove("ok", "err");
      if (ok) {{
        card.classList.add("ok");
        st.textContent = "✓ Dobrze";
        st.style.color = "#1e6b30";
      }} else {{
        card.classList.add("err");
        st.textContent = "✕ Błąd";
        st.style.color = "#b71c1c";
      }}
      saveAll();
      updateScore();
    }}

    function checkAll() {{
      DATA.controlled.forEach((_, i) => checkOne("controlled", i));
      DATA.semi.forEach((_, i) => checkOne("semi", i));
    }}

    function updateScore() {{
      let ok = 0;
      const all = [
        ...DATA.controlled.map((it, i) => [it, `controlled_${{i}}`]),
        ...DATA.semi.map((it, i) => [it, `semi_${{i}}`]),
      ];
      all.forEach(([it, qid]) => {{
        if (isItemCorrect(it, document.getElementById(`in_${{qid}}`).value)) ok += 1;
      }});
      document.getElementById("scoreBox").textContent = `Testy: ${{ok}} / ${{all.length}}`;
    }}

    function analyzeText(areaId, outId) {{
      const raw = areaId.startsWith("txt_") ? areaId : `txt_${{areaId}}`;
      const txt = (document.getElementById(raw).value || "").toLowerCase();
      const targets = ["że", "żeby", "aby", "bo", "ponieważ", "kiedy", "gdy", "jeśli", "jeżeli", "to"];
      const found = targets.filter((w) => new RegExp(`(^|[^a-zA-ZąćęłńóśźżĄĆĘŁŃÓŚŹŻ])${{w}}([^a-zA-ZąćęłńóśźżĄĆĘŁŃÓŚŹŻ]|$)`).test(txt));
      const sentences = txt.split(/[.!?]+/).map((s) => s.trim()).filter(Boolean).length;
      const out = document.getElementById(outId);
      out.textContent = found.length
        ? `Znalezione spójniki/elementy (${{found.length}}): ${{found.join(", ")}} • Zdań: ${{sentences}}`
        : `Na razie nie wykryto docelowych spójników z listy (${{targets.slice(0, 6).join(", ")}}...). Zdań: ${{sentences}}`;
      saveAll();
    }}

    function toggleKeys() {{
      document.body.classList.toggle("show-keys");
    }}

    function saveAll() {{
      const state = {{
        ctrl: DATA.controlled.map((_, i) => document.getElementById(`in_controlled_${{i}}`).value),
        semi: DATA.semi.map((_, i) => document.getElementById(`in_semi_${{i}}`).value),
        pic1: document.getElementById("txt_pic1").value,
        pic2: document.getElementById("txt_pic2").value,
        free: document.getElementById("txt_free").value,
      }};
      try {{ localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); }} catch (e) {{}}
    }}

    function loadAll() {{
      try {{
        const raw = localStorage.getItem(STORAGE_KEY);
        if (!raw) return;
        const st = JSON.parse(raw);
        (st.ctrl || []).forEach((v, i) => {{ if (document.getElementById(`in_controlled_${{i}}`)) document.getElementById(`in_controlled_${{i}}`).value = v; }});
        (st.semi || []).forEach((v, i) => {{ if (document.getElementById(`in_semi_${{i}}`)) document.getElementById(`in_semi_${{i}}`).value = v; }});
        if (st.pic1) document.getElementById("txt_pic1").value = st.pic1;
        if (st.pic2) document.getElementById("txt_pic2").value = st.pic2;
        if (st.free) document.getElementById("txt_free").value = st.free;
      }} catch (e) {{}}
    }}

    function resetAll() {{
      DATA.controlled.forEach((_, i) => {{
        document.getElementById(`in_controlled_${{i}}`).value = "";
        document.getElementById(`st_controlled_${{i}}`).textContent = "";
        document.getElementById(`card_controlled_${{i}}`).classList.remove("ok", "err");
      }});
      DATA.semi.forEach((_, i) => {{
        document.getElementById(`in_semi_${{i}}`).value = "";
        document.getElementById(`st_semi_${{i}}`).textContent = "";
        document.getElementById(`card_semi_${{i}}`).classList.remove("ok", "err");
      }});
      ["txt_pic1", "txt_pic2", "txt_free"].forEach((id) => {{ document.getElementById(id).value = ""; }});
      ["fb_pic1", "fb_pic2", "fb_free"].forEach((id) => {{ document.getElementById(id).textContent = ""; }});
      saveAll();
      updateScore();
    }}

    ["controlled", "semi"].forEach((grp) => {{
      DATA[grp].forEach((_, i) => {{
        const el = document.getElementById(`in_${{grp}}_${{i}}`);
        el.addEventListener("input", saveAll);
        el.addEventListener("keydown", (e) => {{ if (e.key === "Enter") checkOne(grp, i); }});
      }});
    }});
    ["txt_pic1", "txt_pic2", "txt_free"].forEach((id) => {{
      document.getElementById(id).addEventListener("input", saveAll);
    }});

    loadAll();
    updateScore();
  </script>
</body>
</html>
"""


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    out_dir = base_dir / "generated_lessons"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "zdania_zlozone_lesson.html"
    out_file.write_text(build_html(), encoding="utf-8")
    print(f"Урок сохранён: {out_file}")


if __name__ == "__main__":
    main()