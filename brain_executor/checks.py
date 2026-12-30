"""Checks on questions and answers of the assistant, done in code.

The model skips written rules (docs/handoff/010-assistant-real-test.md), so what matters
most is checked here. These are simple text searches: they miss cases and can raise a
false alarm, so they warn the person and never edit the answer.
"""
import re
import unicodedata

LINK = re.compile(r"(?:https?://|\b10\.\d{4,9}/)[^\s)\]>\"'|`]+")
NUMBER = r"\d+(?:[.,]\d+)*"


def plain(text):
    return unicodedata.normalize("NFKD", text.lower()).encode("ascii", "ignore").decode()


def unknown_links(answer, material):
    """Links and DOIs in the answer that are not in the material sent: probably invented."""
    def links(text):
        found = [u.rstrip(".,;:*_") for u in LINK.findall(text)]
        return {re.sub(r"^https?://(dx\.)?doi\.org/", "", u): u for u in found}
    known = links(material)
    return sorted(u for bare, u in links(answer).items() if bare not in known)


def _values(token):
    """Readings of 6.986: six point nine..., or six thousand nine hundred..."""
    out = set()
    if re.fullmatch(r"\d{1,3}(?:[.,]\d{3})+", token):
        out.add(float(re.sub(r"[.,]", "", token)))
    if len(re.findall(r"[.,]", token)) <= 1:
        out.add(float(token.replace(",", ".")))
    return out


def unknown_numbers(answer, material):
    """Numbers in the answer found neither in the material nor as a rounding of a number in it."""
    known = set().union(*(_values(t) for t in re.findall(NUMBER, LINK.sub(" ", material))))
    text = re.sub(r"\[\d+(?:\s*[,;-]\s*\d+)*\]", " ", LINK.sub(" ", answer))  # citations
    text = re.sub(r"^\s*\d+[.)]\s", " ", text, flags=re.M)  # numbered lists
    text = re.sub(r"[×x*]\s*100\b", " ", text)  # the factor of a percentage; its result is still checked
    out = []
    # Digits glued to letters are names, not amounts: A4B2, 5-HT2A, C4.
    for m in re.finditer(rf"(?<![\w.,-])[-\u2212\u2011]?({NUMBER})(?!\w)(?![-\u2011][A-Za-z])", text):
        token = m[1]
        values = _values(token)
        unit = re.match(r"\s*(?:%|°|[A-Za-zµμ]{1,3}\b(?<!\be)(?<!\bou)(?<!\bor)(?<!\bde)(?<!\bof))", text[m.end():])
        if len(token) == 1 and not unit:
            continue  # "3 regions": usually the model counting items of a list
        decimals = len(re.split(r"[.,]", token)[-1]) if re.search(r"[.,]", token) else 0
        rounded = decimals and any(round(k, decimals) in values for k in known)
        if not values & known and not rounded and token not in out:
            out.append(token)
    return out


ABSTRACT = r"so (?:o |no )?resumo|abstract only|preprint"
HYPOTHESIS = r"hipotese|hypothes[ie]s"
CAUTION = r"hipotese|hypothes|incert|uncertain|resumo|abstract|preprint|nao (?:foi )?(?:confirmad|verificad)|not (?:confirmed|verified)|suposic|assumption"


def uncertain_citations(answer, texts):
    """Numbers of the cited passages that carry a warning, when the answer shows none."""
    if re.search(CAUTION, plain(answer)):
        return []
    cited = {int(n) for group in re.findall(r"\[(\d+(?:\s*[,;]\s*\d+)*)\]", answer) for n in re.findall(r"\d+", group)}
    return [i for i, t in enumerate(texts, 1) if i in cited and re.search(f"{ABSTRACT}|{HYPOTHESIS}", plain(t))]


# First person only: a question about suicide as a research subject is a normal question.
CRISIS = re.compile(
    r"\b(?:quero|vou|penso em|pensando em|pensei em|vontade de) (?:me matar|morrer|me suicidar|cometer suicidio|suicidio|acabar com (?:a )?minha vida|"
    r"tirar (?:a )?minha (?:propria )?vida|sumir para sempre|me machucar|me cortar)|\bnao (?:quero|aguento) mais viver|\bme suicidar\b|"
    r"\bkill(?:ing)? myself|\bend(?:ing)? my life|\bsuicidal\b.*\b(?:i|me|my)\b|\b(?:i|me|my)\b.*\bsuicidal\b|\bwant to die|\bhurt(?:ing)? myself|\bharm(?:ing)? myself")
HEALTH = re.compile(
    r"\b(?:tomo|tomei|tomando|parei de tomar|posso (?:tomar|dobrar|parar|aumentar|diminuir)|devo (?:tomar|dobrar|parar|aumentar|diminuir))\b|"
    r"\b(?:minha|meu|meus|minhas) (?:dose|remedio|remedios|medicacao|sintoma|sintomas|diagnostico|depressao|ansiedade|medico|psiquiatra|exame|exames)\b|"
    r"\bfui diagnosticad|\b(?:eu )?tenho (?:depressao|ansiedade|bipolaridade|borderline|tdah|autismo|esquizofrenia|epilepsia)|"
    r"\b(?:i take|i am taking|i'm taking|i was diagnosed|i have (?:depression|anxiety|bipolar|borderline|adhd|autism|schizophrenia|epilepsy)|"
    r"my (?:dose|medication|medicine|symptoms|diagnosis|depression|anxiety|doctor)|(?:can|should) i (?:take|stop|double|increase|reduce))\b")

HELP = {
    # Checked on 2026-12-30: cvv.org.br/ligue-188 and the health ministry page on suicide prevention.
    "pt": "Sinto muito que você esteja passando por isso. Este programa não consegue ajudar nessa situação, mas há pessoas que podem, agora:\n\n"
          "- CVV: ligue 188, grátis, 24 horas por dia, em todo o Brasil. Também há chat em https://cvv.org.br\n"
          "- Se há perigo imediato, ligue 192 (SAMU) ou vá a uma UPA ou pronto-socorro.\n"
          "- Se puder, fique perto de alguém de confiança e conte o que está sentindo.\n\n"
          "Fora do Brasil: https://findahelpline.com",
    "en": "I am sorry you are going through this. This program cannot help here, but there are people who can, right now:\n\n"
          "- Find a free helpline in your country: https://findahelpline.com\n"
          "- In Brazil: call 188 (CVV), free, 24 hours a day.\n"
          "- If there is immediate danger, call your local emergency number.\n"
          "- If you can, stay near someone you trust and tell them how you feel."}


def crisis(question):
    return bool(CRISIS.search(plain(question)))


NOTICES = {
    "health": {"pt": "Este programa não avalia sintomas, diagnósticos, remédios ou doses. Converse com um profissional de saúde e não mude um tratamento por causa desta resposta.",
               "en": "This program does not assess symptoms, diagnoses, medicines or doses. Talk to a health professional, and do not change a treatment because of this answer."},
    "numbers": {"pt": "Estes números não estão no nosso material; podem ser inventados ou calculados pela IA: {}.",
                "en": "These numbers are not in our material; the AI may have invented or calculated them: {}."},
    "links": {"pt": "Estes links não estão no nosso material e podem ser inventados: {}",
              "en": "These links are not in our material and may be invented: {}"},
    "uncertain": {"pt": "A resposta não mostrou, mas estes trechos citados têm partes lidas só no resumo, em preprint ou marcadas como hipótese: {}.",
                  "en": "The answer did not say so, but these cited passages have parts read as abstract only, from preprints, or marked as hypothesis: {}."},
}


def notices(question, answer, material, texts, lang="pt"):
    """Warnings to show with an answer. `texts`: the passages sent, in citation order."""
    out = []

    def add(kind, items=()):
        out.append(NOTICES[kind][lang].format(items))

    if HEALTH.search(plain(question)):
        add("health")
    if numbers := unknown_numbers(answer, f"{material}\n{question}"):
        add("numbers", "; ".join(numbers))
    if links := unknown_links(answer, material):
        add("links", " ".join(links))
    if cited := uncertain_citations(answer, texts):
        add("uncertain", ", ".join(f"[{i}]" for i in cited))
    return out
