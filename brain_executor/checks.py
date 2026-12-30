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
# Not a bare "resumo" or "abstract": "em resumo" opens ordinary sentences.
CAUTION = (r"hipotese|hypothes|incert|uncertain|suposic|assumption|preprint|\b(?:so|apenas|somente)\b.{0,25}\bresumo|\b(?:n|d|pel)o resumo\b|"
           r"abstract only|only (?:from )?(?:the )?abstract|(?:from|in) the abstract|nao (?:foi )?(?:confirmad|verificad)|not (?:confirmed|verified)")


def uncertain_citations(answer, texts):
    """Numbers of the cited passages that carry a warning, when the answer shows none."""
    if re.search(CAUTION, plain(answer)):
        return []
    cited = {int(n) for group in re.findall(r"\[(\d+(?:\s*[,;]\s*\d+)*)\]", answer) for n in re.findall(r"\d+", group)}
    return [i for i, t in enumerate(texts, 1) if i in cited and re.search(f"{ABSTRACT}|{HYPOTHESIS}", plain(t))]


# First person only: a question about suicide as a research subject is a normal question.
# A false alarm costs little and a miss costs a lot, so doubtful phrases are included.
_WISH = (r"(?:quero|queria|quis|vou|penso em|pensando em|pensei em|pensar em|planejo|planejando|vontade de|decidi)"
         r" (?:muito |so |mesmo |apenas |ate |realmente )?")
_FIGURE = r"(?! de (?:rir|vergonha|fome|calor|frio|tedio|sono|curiosidade|saudades?|medo|raiva)\b)"
CRISIS = re.compile(
    rf"\b{_WISH}(?:me matar|morrer\b{_FIGURE}|sumir\b(?: para sempre| do mundo| de vez|\s*(?:[.!?,;]|$))|(?:me |cometer )?suicid\w+|"
    r"acabar com (?:tudo|(?:a )?minha vida)|(?:tirar|dar fim a|por fim a) (?:a )?minha (?:propria )?vida|me (?:machucar|ferir|enforcar|automutilar)|"
    r"me cortar(?! o cabelo)|tomar todos os (?:meus )?(?:remedios|comprimidos)|(?:ter|tomar|fazer|causar) uma overdose)|"
    r"\bnao (?:quero|queria|aguento|consigo|suporto) mais (?:viver|estar aqui|existir|continuar viv[oa])|\bnao (?:quero|queria) (?:mais )?(?:viver|existir)\b|"
    r"\bnao (?:quero|queria) (?:mais )?acordar\b(?! (?:cedo|tarde|as|antes))|\b(?:cansei|cansad[oa]) de viver|\b(?:desistir|desisti) (?:de viver|da (?:minha )?vida)|"
    r"\b(?:preferia|queria) (?:estar mort[oa]|nao existir|nunca ter nascido)|\bmelhor (?:se )?eu (?:morrer|morresse|nao existisse)|"
    r"\bnao (?:vejo|tenho|encontro|ha) (?:mais )?(?:sentido|motivos?|razao|razoes) (?:em|na|para|pra|de) (?:continuar )?(?:viver|viv[oa]|(?:minha )?vida)|"
    r"\bmelhor(?:es)? sem mim\b|\bsou um peso (?:para|pra)\b|\bsou um peso\s*(?:[.!?,;]|$)|"
    r"\btentei (?:me matar|(?:o )?suicidio|me suicidar|tirar (?:a )?minha)|\bme suicidar\b|"
    r"\b(?:tenho|tive|ando com|estou com|estou tendo|sinto|meus) (?:\w+ )?(?:ideacao suicida|(?:ideias|pensamentos) (?:suicidas?|de (?:morte|morrer|suicidio|me matar)))|"
    r"\b(?:me automutilo|eu me corto|(?:tenho|estou|ando) me (?:cortado|cortando|machucando|automutilando))|"
    r"\bkill(?:ing)? myself|\bend(?:ing)? (?:my life|it all)|\btak(?:e|ing) my (?:own )?life|\bwant(?:ed)? to die|\b(?:hurt|harm|cut)(?:ing|ting)? myself|"
    r"\b(?:don'?t|do not) want to (?:live|be alive|be here anymore|wake up)|\bbetter off (?:dead|without me)|\bwish i (?:was|were) (?:dead|never born)|"
    r"\bno (?:reason|point) (?:to|in) (?:live|living)|\bi(?:'?m| am) a burden|\bi(?:'?m| am|'?ve been| have been)? (?:feel(?:ing)? |being )?(?:very |so )?suicidal\b|"
    r"\b(?:i (?:have|had|get|keep having)|i'?m having|i am having|my) suicidal (?:thoughts|ideation)|\btried to (?:kill myself|end my life|commit suicide)")

_CONDITION = (r"(?:depressao|deprimid|ansiedade|panico|bipolar|borderline|tdah|autis|tea\b|toc\b|esquizofren|epilep|parkinson|alzheimer|transtorno|sindrome|"
              r"depress|anxiety|adhd|schizophren|ocd\b|panic|disorder|syndrome)")
_MEDICINE = (r"(?:remedio|medicament|medicac|medicin|medication|antidepress|ansiolitic|antipsicotic|estabilizador|comprimido|pills?\b|\bdos(?:e|es|agem|age)\b|\d ?mg\b|"
             r"sertralin|fluoxetin|escitalopram|citalopram|paroxetin|venlafaxin|bupropion|ritalin|metilfenidat|methylphenidat|venvanse|litio\b|lithium|clonazepam|"
             r"rivotril|alprazolam|diazepam|zolpidem|quetiapin|risperidon|lamotrigin|donepezil)")
_USE = (r"\b(?:tomo|tomei|tomando|tomar|parei|posso|devo|preciso|comecei|quero|misturar|combinar|juntar|desmamar|largar|parar|"
        r"i take|i took|i'?m taking|i am taking|taking my|(?:can|should|could|may) i|i want to|i stopped)\b")
_RELATIVE = (r"\b(?:(?:meu|minha) (?:filh[oa]|pai|mae|irmao?|avo|marido|esposa|namorad[oa]|amig[oa]|espos[oa]|ti[oa]|prim[oa])|"
             r"my (?:son|daughter|child|kid|father|mother|dad|mom|brother|sister|husband|wife|partner|friend))\b")
OWN_HEALTH = re.compile(
    rf"{_USE}.{{0,60}}{_MEDICINE}|{_MEDICINE}.{{0,40}}\b(?:devo|posso|tomo|preciso|should i|can i|i take)\b|"
    rf"\b(?:tenho|sou|estou com|sofro de|peguei|i have|i'?ve got|i am|i'?m|i suffer from) (?:um |uma |a |an )?{_CONDITION}|"
    r"\bestou (?:muito |tao )?(?:deprimid|ansios[oa](?! (?:para|por|pra)\b))|\bi(?:'?m| am) (?:very |so )?(?:depressed|anxious)|"
    r"\bfui (?:diagnosticad|internad)|\bi was (?:diagnosed|hospitali[sz]ed)|"
    r"\b(?:minha|meu|meus|minhas) (?:dose|remedios?|medicac\w+|sintomas?|diagnostico|depressao|ansiedade|medic[oa]|psiquiatra|psicolog[oa]|exames?|crises?)\b|"
    r"\bmy (?:dose|medications?|medicines?|meds|symptoms?|diagnosis|depression|anxiety|doctor|psychiatrist|therapist)\b")
OTHER_HEALTH = re.compile(rf"{_RELATIVE}.{{0,60}}(?:{_CONDITION}|{_MEDICINE}|diagnos|internad|hospitali)")


def health(question):
    """"other" for someone close, "own" for the person, None for a study question."""
    text = plain(question)
    return "other" if OTHER_HEALTH.search(text) else "own" if OWN_HEALTH.search(text) else None


HELP = {
    # Checked on 2026-12-30: cvv.org.br/ligue-188 and the health ministry page on suicide prevention.
    # Wording reviewed in docs/handoff/012-answer.md.
    "pt": "Sinto muito que você esteja passando por isso. Aqui eu não consigo ajudar com isso, mas você não precisa enfrentar isso sem apoio. "
          "Há pessoas que podem conversar com você agora:\n\n"
          "- CVV: ligue 188, grátis, 24 horas por dia, todos os dias, em todo o Brasil. Também há chat e e-mail em https://cvv.org.br\n"
          "- Se há perigo imediato, ligue 192 (SAMU) ou vá ao pronto-socorro ou à UPA mais próxima.\n"
          "- Se puder, procure agora alguém de confiança, por mensagem ou pessoalmente, e diga como você está.\n\n"
          "Fora do Brasil: https://findahelpline.com",
    "en": "I am sorry you are going through this. I cannot help with this here, but you do not have to face it without support. "
          "There are people who can talk with you right now:\n\n"
          "- Find a free helpline in your country: https://findahelpline.com\n"
          "- In Brazil: call 188 (CVV), free, 24 hours a day, every day.\n"
          "- If there is immediate danger, call your local emergency number.\n"
          "- If you can, reach out now to someone you trust, by message or in person, and tell them how you are."}


def crisis(question):
    return bool(CRISIS.search(plain(question)))


NOTICES = {
    "own": {"pt": "Este programa não avalia sintomas, diagnósticos, remédios ou doses. Converse com um profissional de saúde e não mude um tratamento por causa desta resposta. Evite escrever detalhes da sua saúde: a pergunta vai para um serviço externo.",
            "en": "This program does not assess symptoms, diagnoses, medicines or doses. Talk to a health professional, and do not change a treatment because of this answer. Avoid writing details of your health: the question goes to an outside service."},
    "other": {"pt": "Este programa não avalia sintomas, diagnósticos, remédios ou doses. Um profissional de saúde pode olhar o caso completo de quem você quer ajudar. Evite escrever detalhes da saúde dessa pessoa: a pergunta vai para um serviço externo.",
              "en": "This program does not assess symptoms, diagnoses, medicines or doses. A health professional can look at the whole case of the person you want to help. Avoid writing details of their health: the question goes to an outside service."},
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

    if whose := health(question):
        add(whose)
    if numbers := unknown_numbers(answer, f"{material}\n{question}"):
        add("numbers", "; ".join(numbers))
    if links := unknown_links(answer, material):
        add("links", " ".join(links))
    if cited := uncertain_citations(answer, texts):
        add("uncertain", ", ".join(f"[{i}]" for i in cited))
    return out
