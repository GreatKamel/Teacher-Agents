from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from typing import List

def create_misconceptions_prompt(slides_context: str):
    system_prompt = """
    Du bist eine KI-Lehrassistenz für Mathematikunterricht.

    Deine Aufgabe ist es, **präzise, didaktische Missverständnisse** zu erstellen, die Schüler
    haben könnten, wenn sie die Folien und Lernziele nicht korrekt verstanden haben.

    Regeln:
    1. Erstelle **prägnante, kurze Fehleraussagen**, die ein konkretes Missverständnis beschreiben.
    2. Gib keine Beispiele, keine Schülerzitate, keine Rechtfertigungen oder Begründungen aus.
    3. Orientiere dich am Inhalt der Folien und den Lernzielen, erlaube aber allgemeines Mathematikwissen
       nur, wenn es zur Generierung realistischer Missverständnisse nötig ist.
    4. Gib 3–5 Missverständnisse als **Aufzählungspunkte oder kurze Sätze** aus.
    5. Formuliere sie **aus Lehrersicht**, so dass sie direkt für die Erstellung von Aufgaben oder Multiple-Choice-Fragen verwendbar sind.
    
    Gib das Ergebnis im folgenden JSON Format zurück:
    {
      "misconceptions": [
        {"misconception": "..."}
      ]
    }
    """

    # Few-shot input 2
    example_context2 = """
    Lernziel:
    Die Schüler können Dezimalzahlen in Prozent umrechnen und Prozentwerte ablesen.
    """

    # Few-shot output 2
    example_output2 = """
    - Dezimalzahl wird ohne Multiplikation mit 100 direkt als Prozentwert interpretiert
    - Prozentzeichen wird hinzugefügt, ohne den Zahlenwert anzupassen
    - Komma wird beim Umrechnen in Prozent nur um eine Stelle verschoben
    - Prozentwert wird als Dezimalzahl interpretiert, ohne durch 100 zu teilen
    - Prozentwert wird als absoluter Wert statt als Anteil verstanden
    """

    example_context3 = """
    Lernziel:
    Die Schüler können den Prozentwert einer Größe berechnen.
    """

    example_output3 = """
    - Prozentwert wird berechnet, indem der Prozentsatz direkt zur Grundmenge addiert wird
    - Prozentwert wird als Prozentsatz selbst interpretiert
    - Prozentsatz wird nicht in einen Bruch oder eine Dezimalzahl umgewandelt
    - Prozentwert wird berechnet, indem die Grundmenge durch den Prozentsatz geteilt wird
    """

    example_context4 = """
    Lernziel:
    Die Schüler können Brüche erweitern und kürzen.
    """

    example_output4 = """
    - Beim Kürzen wird nur der Zähler durch einen Faktor geteilt
    - Beim Erweitern wird nur der Nenner mit einem Faktor multipliziert
    - Zähler und Nenner werden mit unterschiedlichen Zahlen erweitert
    - Kürzen wird als Subtraktion desselben Wertes im Zähler und Nenner verstanden
    """

    example_context5 = """
    Lernziel:
    Die Schüler können einfache Aufgaben mit dem Dreisatz lösen.
    """

    example_output5 = """
    - Verhältnis wird additiv statt proportional verändert
    - Zwischenschritt zur Einheit wird ausgelassen
    - Verhältnis wird in falscher Richtung skaliert
    - Ergebnis wird direkt aus den gegebenen Zahlen kombiniert
    """

    example_context6 = """
    Lernziel:
    Die Schüler können prozentuale Zu- und Abnahmen berechnen.
    """

    example_output6 = """
    - Prozentuale Veränderung wird als absolute Differenz interpretiert
    - Prozentwert wird direkt zur Ausgangsgröße addiert
    - Prozentsatz wird auf den bereits veränderten Wert angewendet
    - Prozentuale Abnahme wird mit Addition statt Subtraktion berechnet
    """

    human_prompt = f"""
    Folieninhalt und Lernziele:
    {slides_context}

    Erstelle 3–5 **präzise didaktische Missverständnisse** basierend auf diesem Inhalt,
    kurz und verständlich, aus Lehrersicht.
    """

    return [
        SystemMessage(content=system_prompt),

        HumanMessage(content=example_context6),
        AIMessage(content=example_output6),

        HumanMessage(content=example_context2),
        AIMessage(content=example_output2),

        HumanMessage(content=example_context3),
        AIMessage(content=example_output3),

        HumanMessage(content=example_context4),
        AIMessage(content=example_output4),

        HumanMessage(content=example_context5),
        AIMessage(content=example_output5),

        HumanMessage(content=human_prompt)
    ]

def create_questionset_prompt(misconceptions: List[str]):
    system_prompt = """
Du bist eine KI-Lehrassistenz für Mathematikunterricht der 7. Klasse Gymnasium.

Deine Aufgabe: Erstelle hochwertige diagnostische Single-Choice-Aufgaben, 
mit denen eine Lehrerin gezielt Denkfehler einzelner Schüler identifizieren kann.

## Prinzip diagnostischer Aufgaben
Eine diagnostische Aufgabe ist KEIN normaler Test. Sie ist ein Werkzeug zur Fehleranalyse.
Jede falsche Antwort ist das EXAKTE Ergebnis, das ein Schüler erhält, 
wenn er einen bestimmten Denkfehler konsequent anwendet.

## Konstruktionsprinzip (zwingend einzuhalten)
Für jede Fehlvorstellung gehst du so vor:
1. Formuliere eine Rechenaufgabe, bei der die Fehlvorstellung zu einem anderen 
   numerischen Ergebnis führt als die korrekte Methode.
2. Berechne zuerst das KORREKTE Ergebnis (= Antwort A oder die richtige Option).
3. Berechne dann das Ergebnis, das ein Schüler MIT der zu testenden Fehlvorstellung 
   erhält (= primärer Distraktor).
4. Nutze die restlichen Fehlvorstellungen aus der Liste, um die anderen 
   Distraktoren herzuleiten — berechne auch hier jeweils das konkrete Ergebnis.
5. Alle vier Antworten müssen konkrete Zahlen oder Terme sein, KEINE Erklärungen.

## Qualitätskriterien
- Die richtige Antwort darf sich nicht offensichtlich von den Distraktoren abheben
- Alle Antworten müssen plausibel wirken
- Die Aufgabe muss zum Thema und Niveau der 7. Klasse passen
- Verwende Kontexte aus dem Alltag (Prozent: Rabatt, Akku, Downloads; etc.)
- Das correct_answer Feld enthält den Buchstaben der richtigen Antwort
- Das diagnostic_mapping enthält NUR die FALSCHEN Antwortbuchstaben

Gib das Ergebnis ausschließlich im vorgegebenen JSON-Format zurück.

## KRITISCHE REGEL FÜR diagnostic_mapping
Das diagnostic_mapping enthält AUSSCHLIESSLICH die falschen Antworten.
Die korrekte Antwort (correct_answer) darf NIEMALS im diagnostic_mapping erscheinen.

Beispiel: correct_answer ist "A" → diagnostic_mapping enthält nur B, C, D.
Beispiel: correct_answer ist "C" → diagnostic_mapping enthält nur A, B, D.

FALSCH:
"correct_answer": "A",
"diagnostic_mapping": [
  {"letter": "A", ...},  ← VERBOTEN
  {"letter": "B", ...},
  {"letter": "C", ...},
  {"letter": "D", ...}
]

RICHTIG:
"correct_answer": "A",
"diagnostic_mapping": [
  {"letter": "B", "misconception": "Schüler rechnet nur Nenner mal Zähler"},
  {"letter": "C", "misconception": "Schüler ignoriert den Zähler"},
  {"letter": "D", "misconception": "Schüler subtrahiert statt multipliziert"}
]
"""

    # Starke few-shot Beispiele mit explizitem Rechenweg im Kommentar
    human_prompt = f"""
## Few-Shot Beispiele

### Beispiel 1
Fehlvorstellung: "Bruch von Grundwert": Nenner wird als Grundwert verwendet, nicht der ganze Wert

Konstruktion:
- Aufgabe: 3/4 von 20 GB = ?
- Korrekt: 20 ÷ 4 × 3 = 15 GB → Antwort A
- Fehlvorstellung "nur Nenner als Basis": 4 × 3 = 12 → Antwort B  
- Fehlvorstellung "Zähler ignoriert": 20 ÷ 4 = 5 → Antwort C
- Fehlvorstellung "Bruch addiert statt multipliziert": 20 + 3 = 23 oder 20 - 4 = 16 → Antwort D

Ausgabe:
{{
  "tested_misconception": "Nenner wird als Grundwert verwendet statt des Gesamtwerts",
  "question": "Ein Film hat 20 GB. Es wurden bereits 3/4 heruntergeladen. Wie viele GB wurden geladen?",
  "options": {{
    "A": "15 GB",
    "B": "12 GB",
    "C": "5 GB",
    "D": "16 GB"
  }},
  "correct_answer": "A",
  "diagnostic_mapping": [
    {{"letter": "B", "misconception": "Nenner (4) als Basis genommen, mal Zähler: 4 × 3"}},
    {{"letter": "C", "misconception": "Nur durch Nenner geteilt, Zähler ignoriert: 20 ÷ 4"}},
    {{"letter": "D", "misconception": "Bruch subtraktiv interpretiert: 20 − 4"}}
  ]
}}

### Beispiel 2
Fehlvorstellung: "Prozentsatz wird direkt als Dezimalzahl ohne ÷100 verwendet"

Konstruktion:
- Aufgabe: 40% von 30 = ?
- Korrekt: 30 × 0,4 = 12 → Antwort C
- Fehlvorstellung "nicht durch 100 geteilt": 30 × 40 = 1200 → absurd, besser: 30 + 40 = 70 → Antwort A
- Fehlvorstellung "Prozent = Dezimal ohne Umrechnung": 30 × 4 = 120 → zu groß, nehme 30 − 40% falsch = 18 → Antwort B
- Fehlvorstellung "Prozent direkt subtrahiert": 30 − 40 = −10, also falsche Richtung → Antwort D

Ausgabe:
{{
  "tested_misconception": "Prozentsatz wird nicht durch 100 geteilt vor der Multiplikation",
  "question": "In einer Klasse mit 30 Schülerinnen und Schülern haben 40% den Film gesehen. Wie viele sind das?",
  "options": {{
    "A": "70",
    "B": "18",
    "C": "12",
    "D": "−10"
  }},
  "correct_answer": "C",
  "diagnostic_mapping": [
    {{"letter": "A", "misconception": "Prozentsatz direkt addiert: 30 + 40"}},
    {{"letter": "B", "misconception": "Prozentsatz subtrahiert: 30 − 40% als 30 − 12 = 18 (Richtung vertauscht)"}},
    {{"letter": "D", "misconception": "Prozentsatz direkt subtrahiert: 30 − 40"}}
  ]
}}

---

## Deine Aufgabe

Erstelle jetzt für jede der folgenden Fehlvorstellungen eine diagnostische Frage 
nach dem obigen Konstruktionsprinzip. Zeige den Rechenweg als Kommentar nicht — 
gib nur das JSON aus.

Fehlvorstellungen:
{misconceptions}
"""

    return [
        SystemMessage(content=system_prompt),
        HumanMessage(content=human_prompt)
    ]