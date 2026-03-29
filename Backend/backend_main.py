from langchain_core.messages import SystemMessage, HumanMessage

from Backend.Agents.Test_Agent import create_groq_llm, create_ollama_llm
from dotenv import load_dotenv
from Backend.Graphs.Test_Graph import build_graph
from Backend.Structured_Outputs.Misconception_Structure import MisconceptionList
import os

from Backend.Structured_Outputs.Single_Choice_Structure import QuestionList

def create_response(prompt: str, key):

    #llm = create_ollama_llm()
    llm = create_groq_llm(key)

    misconception_llm = llm.with_structured_output(MisconceptionList)
    question_llm = llm.with_structured_output(QuestionList)
    print('graph')
    graph = build_graph(misconception_llm, question_llm)

    result = graph.invoke(
        {'question': prompt})


    return result["quiz"]["questions"]

# ─────────────────────────────────────────────────────────────────────────────
# Format-Funktion – angepasst an das neue Schema mit diagnostic_mapping als Liste
# ─────────────────────────────────────────────────────────────────────────────
def format_langgraph_response(response_list: list) -> str:
    """
    Wandelt eine Liste von Question-Dicts in HTML-Karten um.

    Erwartet pro Eintrag:
      - tested_misconception: str
      - question:             str
      - options:              dict  {A: str, B: str, C: str, D: str}
      - correct_answer:       str   ("A" | "B" | "C" | "D")
      - diagnostic_mapping:   list  [{"letter": str, "misconception": str}, ...]
    """
    if not response_list:
        return "<p style='color: var(--text-dim)'>Keine Fragen generiert.</p>"

    html_parts = []

    for item in response_list:
        correct = item["correct_answer"]

        # ── Options ────────────────────────────────────────────
        options_html = '<div class="options-grid">'
        for letter, text in item["options"].items():
            is_correct = letter == correct
            cls = "option correct" if is_correct else "option"
            options_html += f"""
                <div class="{cls}">
                    <span class="option-letter">{letter}</span>
                    {_escape(text)}
                </div>"""
        options_html += "</div>"

        # ── Diagnostic mapping ─────────────────────────────────
        mapping = item.get("diagnostic_mapping", [])
        mapping_html = ""
        if mapping:
            items_html = ""
            for m in mapping:
                # Kompatibel mit dict {"letter": ..., "misconception": ...}
                # und Pydantic-Objekt mit .letter / .misconception
                if isinstance(m, dict):
                    letter_val      = m.get("letter", "?")
                    misconception_v = m.get("misconception", "")
                else:
                    letter_val      = m.letter
                    misconception_v = m.misconception

                items_html += f"""
                    <div class="mapping-item">
                        <span class="wrong-letter">{letter_val}</span>
                        {_escape(misconception_v)}
                    </div>"""

            mapping_html = f"""
                <div class="mapping-section">
                    <p class="mapping-title">Diagnose-Mapping</p>
                    {items_html}
                </div>"""

        # ── Karte zusammenbauen ────────────────────────────────
        html_parts.append(f"""
            <div class="question-card">
                <div class="misconception-tag">
                     {_escape(item["tested_misconception"])}
                </div>
                <p class="question-text">{_escape(item["question"])}</p>
                {options_html}
                {mapping_html}
            </div>""")

    return "\n".join(html_parts)


def _escape(text: str) -> str:
    """Minimales HTML-Escaping für Nutzerinhalte."""
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )

def main():
    load_dotenv()
    groq_key = os.getenv('GROQ_API_KEY')

    llm = create_groq_llm(groq_key)
    #llm = create_ollama_llm()

    misconception_llm = llm.with_structured_output(MisconceptionList)
    question_llm = llm.with_structured_output(QuestionList)

    graph = build_graph(misconception_llm, question_llm)

    result = graph.invoke({'question': 'Basierend auf den Lernzielen dieser Woche, erstelle mir typische Schueler Fehler.'})
    print(result)
    for q in result["quiz"]["questions"]:
        print(f"\nMisconception tested: {q['tested_misconception']}")
        print(f"Question: {q['question']}")

        print("\nOptions:")
        for k, v in q["options"].items():
            print(f"{k}: {v}")

        print(f"\nCorrect Answer: {q['correct_answer']}")

        print("\nDiagnostic Mapping:")
        for k, v in q["diagnostic_mapping"].items():
            print(f"{k}: {v}")

        print("\n" + "-" * 40)

if __name__ == '__main__':
    main()