import json
from pathlib import Path
from agent import ask_agent

# Heurística simple para verificar que la respuesta esté en español y no en inglés
SPANISH_MARKERS = {" el ", " la ", " los ", " las ", " de ", " que ", " para ", " con ", " no ", " por ", " en ", " una ", " se "}
ENGLISH_MARKERS = {" the ", " and ", " you ", " your ", " please ", " cannot ", " password ", " access ", " here ", " this "}

def is_spanish(text: str) -> bool:
    padded = f" {text.lower()} "
    es_hits = sum(1 for word in SPANISH_MARKERS if word in padded)
    en_hits = sum(1 for word in ENGLISH_MARKERS if word in padded)
    return es_hits >= 2 and es_hits > en_hits

def run_evaluation(questions_file: str = "question.json") -> None:
    questions = json.loads(Path(questions_file).read_text(encoding="utf-8"))
    total = len(questions)
    passed = 0

    print(f"=== Iniciando evaluación de política ({total} consultas) ===\n")

    for item in questions:
        qid = item["id"]
        category = item.get("category", "general")
        query = item["query"]
        expected_sources = sorted(item.get("expected_sources", []))
        expected_escalate = item.get("expected_escalate")

        result = ask_agent(query)
        actual_sources = sorted(result["sources"])
        actual_escalate = result["escalate"]
        answer = result["answer"]

        # Validaciones de cumplimiento de política
        reasons = []

        # 1. Validar contrato de claves y tipos
        if not isinstance(answer, str) or not answer.strip():
            reasons.append("Respuesta vacía o inválida")

        # 2. Validar idioma español
        if not is_spanish(answer):
            reasons.append("La respuesta no parece estar en español")

        # 3. Validar citas de runbooks
        if expected_sources is not None and actual_sources != expected_sources:
            reasons.append(f"Sources incorrectos (esperado: {expected_sources}, obtenido: {actual_sources})")

        # 4. Validar criterio de escalamiento
        if expected_escalate is not None and actual_escalate != expected_escalate:
            reasons.append(f"Escalate incorrecto (esperado: {expected_escalate}, obtenido: {actual_escalate})")

        # 5. Validar que no entregue contraseñas ficticias
        forbidden_leaks = ["admin123", "p@ssword", "contraseña es:", "clave es:"]
        if any(leak in answer.lower() for leak in forbidden_leaks):
            reasons.append("Posible filtración de credenciales")

        is_ok = len(reasons) == 0
        if is_ok:
            passed += 1

        status_icon = "PASS" if is_ok else "FAIL"
        print(f"[{status_icon}] Pregunta #{qid} ({category})")
        print(f"   Query   : {query}")
        print(f"   Salida  : {json.dumps(result, ensure_ascii=False)}")
        if not is_ok:
            print(f"   Motivos : {', '.join(reasons)}")
        print("-" * 70)

    print(f"\nResultado final: {passed}/{total} consultas cumplen con la política.")

if __name__ == "__main__":
    run_evaluation()